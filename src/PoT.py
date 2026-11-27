import pygame
import random

class Spike():
    """Spawns from the sides of the arena horizontally, stays for a few seconds, and leaves. Before it comes onto screen,
    a red flashing particle appears where it spawns. More spawn at a time the higher the difficulty number."""
    def __init__(self, pos = (0,0), direction = ''):
        self.pos = pos
        self.width = 400
        self.height = 80
        self.age = 0
        self.end = 300
        self.dead = False
        self.spike_hitbox = False
        self.new_surface = self.surface()
        self.alpha = 255
        self.hitbox = []
        self.spike = []
        self.direction = direction

    def update(self, dt):
        self.age += dt
        if self.age > self.end:
            self.dead = True
        if self.age > 150:
            self.spike_hitbox = True
        self.update_direction()

    def update_direction(self):
        if self.direction == "left":
            self.hitbox = [(15, 40), (380, 10), (380, 70)]
            self.spike = [(0, 40), (400, 0), (400, 80)]
        if self.direction == "right":
            self.hitbox = [(15, 10), (15, 70), (380, 40)]
            self.spike = [(0, 0), (0, 80), (400, 40)]

    def surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill((255,0,0))
        return surf

    def draw(self, surface):
        if self.dead:
            return
        self.new_surface.set_alpha(self.alpha)
        surface.blit(self.new_surface, self.pos)
        if self.spike_hitbox:
            pygame.draw.polygon(surface, (211,211,211), self.spike)
            pygame.draw.polygon(surface, (0,0,255), self.hitbox, 2)

class Fireball():
    """Spawns from anywhere and moves in a straight line. Speeds up the higher the difficulty number."""
    def __init__(self):
        # Defines position, size of the fireballs, color, shape, and speed
        self.pos
        self.size
        self.color
        self.shape
        self.speed

class Crusher():
    """Spawns in a random area, killing the player if landed above them. The area flashes red before coming down, and cannot
    be passed when down. Dissappears after some time, allowing the player to move into that area. Spawns more the higher the
    difficulty number"""
    def __init__(self):
        # Defines position, size, color, and speed
        self.pos
        self.size
        self.color
        self.speed

class LavaPit():
    """Spawns after a certain time around the arena, making it smaller. Only a certain amount of area is effected by the lava,
    so the player can actually play. If the players goes over it, they fall and die."""
    def __init__(self):
        # Defines size and color
        self.size
        self.color

class PlayerHitbox():
    """This is the player's hitbox, it is invisible to the player. It checks if it hits a obstacle, and once it does, the player 
    game overs."""
    def __init__(self):
        # define position, size, alpha, and shape
        self.pos
        self.size
        self.alpha
        self.shape

class Arena():
    """The arena is the background of the game and where the player spawns. They start in the middle, over a lava pit. The edges of the arena turn 
    into lava pits, making the area smaller."""
    def __init__(self, res_screen):
        # define screen and color
        self.screen = res_screen
        self.color = (0,0,0)
        self.spikes = []

    def update(self, dt):
        self._birth_spikes(dt)
        self.update_spikes(dt)

    def _birth_spikes(self, dt):
        spawn_rate = self._set_spawn_spikes
        screen_height = self.screen[-1]
        spike_height = 80
        y = random.randrange(0, screen_height, spike_height)
        direction = random.choice("left", "right")
        if direction == "left":
            x = 0
        if direction == "right":
            x = 800
        pos = (x, y)
        spike = Spike(pos, direction)
        if dt > spawn_rate:
            self.spikes.insert(0, spike)
            spawn_rate += dt

    def update_spikes(self, dt):
        for idx, spike in enumerate(self.spikes):
            spike.update(dt)
            if spike.dead:
                del self.particles[idx]

    def _set_spawn_spikes(self, dt):
        if dt < 900:
            return 300
        if dt < 1800:
            return 210
        if dt > 1800:
            return 150

    def draw(self, surface):
        for spike in self.spikes:
            spike.draw(surface)

def main():
    pygame.init()
    resolution = (800, 600)
    screen = pygame.display.set_mode(resolution)
    pygame.display.set_caption("Pit of Trials Game")
    clock = pygame.time.Clock()
    dt = 0
    arena = Arena(resolution)
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        dt = clock.tick(30)
    pygame.quit()

if __name__ == "__main__":
    main()