import json
import os
import sys
from pathlib import Path

from .config import COLORBLIND_ORDER, LANGUAGES
from .paths import BASE_DIR, user_data_dir

DEFAULTS = {
    "language": "pt",
    "colorblind_mode": "normal",
    "setup_done": False,
    "music_volume": 0.5,
    "sfx_volume": 0.7,
    "fullscreen": False,
    "highscore": 0,
    "boss_defeated_ever": False,
    "total_kills": 0,
    "best_phase": 0,
    "runs": 0,
}


class SaveData:
    """Configurações + progresso num único arquivo JSON na pasta do usuário."""

    def __init__(self, path=None):
        self.path = Path(path) if path else user_data_dir() / "save.json"
        self.data = dict(DEFAULTS)
        self.load()

    def __getattr__(self, name):
        data = self.__dict__.get("data")
        if data is not None and name in data:
            return data[name]
        raise AttributeError(name)

    def set(self, key, value, save=True):
        self.data[key] = value
        if save:
            self.save()

    def load(self):
        if self.path.exists():
            try:
                with open(self.path, "r", encoding="utf-8") as f:
                    self.data.update(json.load(f))
            except (OSError, ValueError) as e:
                print(f"[save] Não foi possível ler {self.path}: {e}", file=sys.stderr)
        else:
            self._migrate_legacy()
        self._sanitize()

    def save(self):
        tmp = self.path.with_suffix(".tmp")
        try:
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(self.data, f, indent=2)
            os.replace(tmp, self.path)
        except OSError as e:
            print(f"[save] Não foi possível salvar em {self.path}: {e}", file=sys.stderr)

    def _sanitize(self):
        if self.data["language"] not in LANGUAGES:
            self.data["language"] = DEFAULTS["language"]
        if self.data["colorblind_mode"] not in COLORBLIND_ORDER:
            self.data["colorblind_mode"] = DEFAULTS["colorblind_mode"]
        for key in ("music_volume", "sfx_volume"):
            self.data[key] = min(1.0, max(0.0, float(self.data[key])))

    def _migrate_legacy(self):
        """Importa os arquivos da versão antiga (highscore.json / language_settings.json)."""
        migrated = False
        for folder in {BASE_DIR, Path.cwd()}:
            settings = folder / "language_settings.json"
            score = folder / "highscore.json"
            try:
                if settings.exists():
                    with open(settings, "r", encoding="utf-8") as f:
                        old = json.load(f)
                    self.data["language"] = old.get("language", self.data["language"])
                    self.data["colorblind_mode"] = old.get(
                        "colorblind_mode", self.data["colorblind_mode"]
                    )
                    self.data["setup_done"] = bool(old.get("first_setup_done", False))
                    migrated = True
                if score.exists():
                    with open(score, "r", encoding="utf-8") as f:
                        old_score = int(json.load(f).get("highscore", 0))
                    self.data["highscore"] = max(self.data["highscore"], old_score)
                    migrated = True
            except (OSError, ValueError, TypeError):
                pass
        if migrated:
            self._sanitize()
            self.save()

    def submit_run(self, score, kills, phase, boss_defeated):
        """Registra o fim de uma partida. Retorna True se for novo recorde."""
        new_record = score > self.data["highscore"]
        if new_record:
            self.data["highscore"] = score
        self.data["total_kills"] += kills
        self.data["best_phase"] = max(self.data["best_phase"], phase)
        self.data["boss_defeated_ever"] = self.data["boss_defeated_ever"] or boss_defeated
        self.data["runs"] += 1
        self.save()
        return new_record

    def reset_progress(self):
        for key in ("highscore", "boss_defeated_ever", "total_kills", "best_phase", "runs"):
            self.data[key] = DEFAULTS[key]
        self.save()
