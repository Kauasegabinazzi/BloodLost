import pygame

LEFT = "left"
RIGHT = "right"
UP = "up"
DOWN = "down"
JUMP = "jump"
WHIP = "whip"
KNIFE = "knife"
PAUSE = "pause"
CONFIRM = "confirm"
BACK = "back"

KEYBOARD = {
    LEFT: (pygame.K_a, pygame.K_LEFT),
    RIGHT: (pygame.K_d, pygame.K_RIGHT),
    UP: (pygame.K_w, pygame.K_UP),
    DOWN: (pygame.K_s, pygame.K_DOWN),
    JUMP: (pygame.K_SPACE, pygame.K_w, pygame.K_UP),
    WHIP: (pygame.K_z, pygame.K_q, pygame.K_j),
    KNIFE: (pygame.K_x, pygame.K_e, pygame.K_k),
    PAUSE: (pygame.K_ESCAPE, pygame.K_p),
    CONFIRM: (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE),
    BACK: (pygame.K_ESCAPE, pygame.K_BACKSPACE),
}

# Layout Xbox/XInput (SDL2 no Windows).
GAMEPAD = {
    JUMP: (0,),
    CONFIRM: (0,),
    BACK: (1,),
    WHIP: (2,),
    KNIFE: (3, 1),
    PAUSE: (7,),
}

AXIS_DEADZONE = 0.5


class Input:
    """Traduz eventos de teclado/controle em ações do jogo."""

    def __init__(self):
        self.joysticks = {}
        self._axis_state = {}

    def handle_device_event(self, event):
        if event.type == pygame.JOYDEVICEADDED:
            joy = pygame.joystick.Joystick(event.device_index)
            self.joysticks[joy.get_instance_id()] = joy
        elif event.type == pygame.JOYDEVICEREMOVED:
            self.joysticks.pop(event.instance_id, None)

    def actions_from_event(self, event):
        """Ações disparadas (apertadas) por este evento."""
        if event.type == pygame.KEYDOWN:
            return [a for a, keys in KEYBOARD.items() if event.key in keys]
        if event.type == pygame.JOYBUTTONDOWN:
            return [a for a, buttons in GAMEPAD.items() if event.button in buttons]
        if event.type == pygame.JOYHATMOTION:
            x, y = event.value
            return [a for a, on in ((LEFT, x < 0), (RIGHT, x > 0), (UP, y > 0), (DOWN, y < 0)) if on]
        if event.type == pygame.JOYAXISMOTION and event.axis in (0, 1):
            key = (event.instance_id, event.axis)
            direction = 0
            if event.value > AXIS_DEADZONE:
                direction = 1
            elif event.value < -AXIS_DEADZONE:
                direction = -1
            previous = self._axis_state.get(key, 0)
            self._axis_state[key] = direction
            if direction == 0 or direction == previous:
                return []
            if event.axis == 0:
                return [RIGHT if direction > 0 else LEFT]
            return [DOWN if direction > 0 else UP]
        return []

    def released_from_event(self, event):
        if event.type == pygame.KEYUP:
            return [a for a, keys in KEYBOARD.items() if event.key in keys]
        if event.type == pygame.JOYBUTTONUP:
            return [a for a, buttons in GAMEPAD.items() if event.button in buttons]
        return []

    def held(self, action):
        pressed = pygame.key.get_pressed()
        if any(pressed[k] for k in KEYBOARD.get(action, ())):
            return True
        for joy in self.joysticks.values():
            if any(joy.get_button(b) for b in GAMEPAD.get(action, ()) if b < joy.get_numbuttons()):
                return True
            if action in (LEFT, RIGHT) and joy.get_numaxes() > 0:
                x = joy.get_axis(0)
                if (action == LEFT and x < -AXIS_DEADZONE) or (action == RIGHT and x > AXIS_DEADZONE):
                    return True
            if action in (LEFT, RIGHT) and joy.get_numhats() > 0:
                hx = joy.get_hat(0)[0]
                if (action == LEFT and hx < 0) or (action == RIGHT and hx > 0):
                    return True
        return False
