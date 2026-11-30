PHASE_NAMES = {
    "en": [
        "Castle Entrance",
        "Dark Corridors",
        "Ancient Library",
        "Vampire's Chamber",
        "Dracula's Lair",
    ],
    "pt": [
        "Entrada do Castelo",
        "Corredores Sombrios",
        "Biblioteca Antiga",
        "Câmara do Vampiro",
        "Covil do Drácula",
    ],
}

COLORBLIND_NAMES = {
    "normal": {"en": "Normal vision", "pt": "Visão normal"},
    "protanomalia": {"en": "Protanomaly", "pt": "Protanomalia"},
    "deuteranomalia": {"en": "Deuteranomaly", "pt": "Deuteranomalia"},
    "tritanomalia": {"en": "Tritanomaly", "pt": "Tritanomalia"},
}

COLORBLIND_DESCRIPTIONS = {
    "normal": {"en": "Original colors", "pt": "Cores originais"},
    "protanomalia": {"en": "Reduced sensitivity to red", "pt": "Menor sensibilidade ao vermelho"},
    "deuteranomalia": {"en": "Reduced sensitivity to green", "pt": "Menor sensibilidade ao verde"},
    "tritanomalia": {"en": "Reduced sensitivity to blue", "pt": "Menor sensibilidade ao azul"},
}

LANGUAGE_NAMES = {"pt": "Português", "en": "English"}

TEXTS = {
    "en": {
        "title": "BloodLost",
        "menu_start": "START",
        "menu_instructions": "HOW TO PLAY",
        "menu_highscores": "HALL OF FAME",
        "menu_settings": "SETTINGS",
        "menu_quit": "QUIT",
        "best_score": "Best score: {}",
        "hint_menu": "W/S or arrows to move  -  Enter to select",
        "hint_back": "Esc to go back",
        "setup_title": "INITIAL SETUP",
        "setup_subtitle": "Choose your language and color mode",
        "setup_language": "Language: {}",
        "setup_color": "Color mode: {}",
        "setup_preview": "Preview",
        "setup_hint": "W/S choose row  -  A/D change  -  Enter to confirm",
        "settings_title": "SETTINGS",
        "music_volume": "Music: {}%",
        "sfx_volume": "Effects: {}%",
        "language": "Language: {}",
        "color_mode": "Color mode: {}",
        "fullscreen": "Fullscreen: {}",
        "on": "On",
        "off": "Off",
        "reset_progress": "Reset progress",
        "reset_confirm": "Press Enter again to confirm",
        "reset_done": "Progress reset!",
        "back": "Back",
        "hint_settings": "A/D to change  -  Esc to go back",
        "instr_title": "HOW TO PLAY",
        "instr_page": "Page {}/{}  -  A/D to switch  -  Esc to go back",
        "instr_controls": "CONTROLS",
        "instr_keyboard": [
            ("Move", "A / D  or  arrows"),
            ("Jump", "Space / W / Up  (hold to jump higher)"),
            ("Whip", "Z  or  Q"),
            ("Throw knife", "X  or  E"),
            ("Pause", "Esc  or  P"),
            ("Fullscreen", "F11"),
        ],
        "instr_gamepad": "Gamepad: A jump  -  X whip  -  Y/B knife  -  Start pause",
        "instr_gameplay": "GAMEPLAY",
        "instr_rules": [
            "Survive the waves of creatures in Dracula's castle.",
            "Land on an enemy to stomp it: +50 points.",
            "Destroy an enemy with whip or knife: +20 points.",
            "Knights need two knife hits. The whip kills instantly.",
            "Defeated enemies sometimes drop a heart.",
            "Every 200 points you reach a new stage, and it gets faster.",
            "At 800 points Dracula appears. Defeat him: +1000 points.",
            "In his second form he attacks faster and aims at you.",
        ],
        "hall_of_fame": "HALL OF FAME",
        "hof_best": "Best score: {}",
        "hof_rank": "Rank: {}",
        "hof_boss_yes": "Dracula: DEFEATED",
        "hof_boss_no": "Dracula: not defeated yet",
        "hof_kills": "Enemies destroyed: {}",
        "hof_phase": "Furthest stage: {}",
        "hof_runs": "Runs played: {}",
        "no_records": "No records yet!",
        "loading_lore": [
            "Count Dracula has returned...",
            "Darkness spreads through the castle...",
            "His thirst for blood is insatiable...",
            "Prepare to face the ancient evil...",
            "The hunt begins.",
        ],
        "loading_skip": "Enter / Space to skip",
        "hud_score": "SCORE {}",
        "hud_best": "BEST {}",
        "hud_phase": "STAGE {}: {}",
        "hud_next_phase": "Next stage in {} pts",
        "hud_boss_in": "Dracula appears in {} pts",
        "hud_whip": "WHIP [Z]",
        "hud_knife": "KNIFE [X]",
        "phase_banner": "Stage {}",
        "combo": "Combo x{}!",
        "boss_name": "Count Dracula",
        "boss_approaching": "DRACULA APPROACHES!",
        "boss_enraged": "DRACULA IS ENRAGED!",
        "boss_defeated": "DRACULA DEFEATED!",
        "new_record": "NEW RECORD!",
        "life_up": "+1 LIFE",
        "paused": "PAUSED",
        "pause_resume": "Resume",
        "pause_restart": "Restart",
        "pause_settings": "Settings",
        "pause_menu": "Main menu",
        "game_over": "YOU HAVE FALLEN",
        "victory": "VICTORY!",
        "victory_sub": "The castle is free from Dracula... for now.",
        "your_score": "Score: {}",
        "best": "Best: {}",
        "stat_kills": "Enemies destroyed: {}",
        "stat_stomps": "Enemies stomped: {}",
        "stat_phase": "Stage reached: {}",
        "stat_time": "Time: {}",
        "play_again": "Play again",
        "main_menu": "Main menu",
        "ranks": {
            "vampire_slayer": "VAMPIRE SLAYER",
            "dark_knight": "DARK KNIGHT",
            "castle_explorer": "CASTLE EXPLORER",
            "brave_warrior": "BRAVE WARRIOR",
            "novice_hunter": "NOVICE HUNTER",
        },
    },
    "pt": {
        "title": "BloodLost",
        "menu_start": "INICIAR",
        "menu_instructions": "COMO JOGAR",
        "menu_highscores": "HALL DA FAMA",
        "menu_settings": "CONFIGURAÇÕES",
        "menu_quit": "SAIR",
        "best_score": "Recorde: {}",
        "hint_menu": "W/S ou setas para mover  -  Enter para selecionar",
        "hint_back": "Esc para voltar",
        "setup_title": "CONFIGURAÇÃO INICIAL",
        "setup_subtitle": "Escolha o idioma e o modo de cor",
        "setup_language": "Idioma: {}",
        "setup_color": "Modo de cor: {}",
        "setup_preview": "Prévia",
        "setup_hint": "W/S escolhe a linha  -  A/D altera  -  Enter confirma",
        "settings_title": "CONFIGURAÇÕES",
        "music_volume": "Música: {}%",
        "sfx_volume": "Efeitos: {}%",
        "language": "Idioma: {}",
        "color_mode": "Modo de cor: {}",
        "fullscreen": "Tela cheia: {}",
        "on": "Sim",
        "off": "Não",
        "reset_progress": "Apagar progresso",
        "reset_confirm": "Aperte Enter de novo para confirmar",
        "reset_done": "Progresso apagado!",
        "back": "Voltar",
        "hint_settings": "A/D para alterar  -  Esc para voltar",
        "instr_title": "COMO JOGAR",
        "instr_page": "Página {}/{}  -  A/D troca  -  Esc volta",
        "instr_controls": "CONTROLES",
        "instr_keyboard": [
            ("Mover", "A / D  ou  setas"),
            ("Pular", "Espaço / W / Cima  (segure para pular mais alto)"),
            ("Chicote", "Z  ou  Q"),
            ("Atirar faca", "X  ou  E"),
            ("Pausar", "Esc  ou  P"),
            ("Tela cheia", "F11"),
        ],
        "instr_gamepad": "Controle: A pula  -  X chicote  -  Y/B faca  -  Start pausa",
        "instr_gameplay": "JOGABILIDADE",
        "instr_rules": [
            "Sobreviva às criaturas do castelo do Drácula.",
            "Caia em cima de um inimigo para esmagá-lo: +50 pontos.",
            "Destrua um inimigo com chicote ou faca: +20 pontos.",
            "Cavaleiros aguentam duas facas. O chicote mata na hora.",
            "Inimigos derrotados às vezes deixam um coração.",
            "A cada 200 pontos você avança de fase, e fica mais rápido.",
            "Aos 800 pontos o Drácula aparece. Derrote-o: +1000 pontos.",
            "Na segunda forma ele ataca mais rápido e mira em você.",
        ],
        "hall_of_fame": "HALL DA FAMA",
        "hof_best": "Recorde: {}",
        "hof_rank": "Título: {}",
        "hof_boss_yes": "Drácula: DERROTADO",
        "hof_boss_no": "Drácula: ainda não derrotado",
        "hof_kills": "Inimigos destruídos: {}",
        "hof_phase": "Fase mais distante: {}",
        "hof_runs": "Partidas jogadas: {}",
        "no_records": "Nenhum recorde ainda!",
        "loading_lore": [
            "O Conde Drácula retornou...",
            "As trevas se espalham pelo castelo...",
            "Sua sede de sangue é insaciável...",
            "Prepare-se para enfrentar o mal ancestral...",
            "A caçada começa.",
        ],
        "loading_skip": "Enter / Espaço para pular",
        "hud_score": "PONTOS {}",
        "hud_best": "RECORDE {}",
        "hud_phase": "FASE {}: {}",
        "hud_next_phase": "Próxima fase em {} pts",
        "hud_boss_in": "Drácula aparece em {} pts",
        "hud_whip": "CHICOTE [Z]",
        "hud_knife": "FACA [X]",
        "phase_banner": "Fase {}",
        "combo": "Combo x{}!",
        "boss_name": "Conde Drácula",
        "boss_approaching": "O DRÁCULA SE APROXIMA!",
        "boss_enraged": "O DRÁCULA ESTÁ FURIOSO!",
        "boss_defeated": "DRÁCULA DERROTADO!",
        "new_record": "NOVO RECORDE!",
        "life_up": "+1 VIDA",
        "paused": "PAUSADO",
        "pause_resume": "Continuar",
        "pause_restart": "Reiniciar",
        "pause_settings": "Configurações",
        "pause_menu": "Menu principal",
        "game_over": "VOCÊ CAIU",
        "victory": "VITÓRIA!",
        "victory_sub": "O castelo está livre do Drácula... por enquanto.",
        "your_score": "Pontuação: {}",
        "best": "Recorde: {}",
        "stat_kills": "Inimigos destruídos: {}",
        "stat_stomps": "Inimigos esmagados: {}",
        "stat_phase": "Fase alcançada: {}",
        "stat_time": "Tempo: {}",
        "play_again": "Jogar de novo",
        "main_menu": "Menu principal",
        "ranks": {
            "vampire_slayer": "CAÇADOR DE VAMPIROS",
            "dark_knight": "CAVALEIRO SOMBRIO",
            "castle_explorer": "EXPLORADOR DO CASTELO",
            "brave_warrior": "GUERREIRO CORAJOSO",
            "novice_hunter": "CAÇADOR NOVATO",
        },
    },
}


class Localization:
    def __init__(self, save):
        self.save = save

    @property
    def lang(self):
        return self.save.language

    def get(self, key, *args):
        value = TEXTS[self.lang].get(key, TEXTS["en"].get(key, key))
        if args and isinstance(value, str):
            return value.format(*args)
        return value

    def phase_name(self, index):
        names = PHASE_NAMES[self.lang]
        return names[index] if 0 <= index < len(names) else "?"

    def color_name(self, mode):
        return COLORBLIND_NAMES[mode][self.lang]

    def color_description(self, mode):
        return COLORBLIND_DESCRIPTIONS[mode][self.lang]

    def rank(self, score, boss_defeated):
        ranks = self.get("ranks")
        if boss_defeated:
            return ranks["vampire_slayer"], (255, 60, 60)
        if score >= 600:
            return ranks["dark_knight"], (190, 90, 220)
        if score >= 400:
            return ranks["castle_explorer"], (120, 140, 255)
        if score >= 200:
            return ranks["brave_warrior"], (255, 150, 50)
        return ranks["novice_hunter"], (170, 170, 170)
