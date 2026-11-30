import pygame
import random

class Spike():
    """Spawns from the sides of the arena horizontally, stays for a few seconds, and leaves. Before it comes onto screen,
    a red flashing particle appears where it spawns. More spawn at a time the higher the difficulty number."""
    def __init__(self, pos = (0,0), direction = ''):
        self.pos = pos
        self.width = 400
        self.height = 75
        self.age = 0
        self.end = 1800
        self.dead = False
        self.spike_hitbox = False
        self.new_surface = self.surface()
        self.hitbox = []
        self.spike = []
        self.direction = direction

    def update(self, dt):
        self.age += dt
        if self.age > self.end:
            self.dead = True
        if self.age > 900:
            self.spike_hitbox = True
        self.update_direction()

    def update_direction(self):
        x, y = self.pos
        if self.direction == "right":
            self.hitbox = [(x + 15, y + 35), (x + 380, y + 15), (x + 380, y + 60)]
            self.spike = [(x, y + 35), (x + 400, y + 5), (x + 400, y + 70)]
        if self.direction == "left":
            self.hitbox = [(x + 15, y + 15), (x + 15, y + 60), (x + 380, y + 35)]
            self.spike = [(x, y + 5), (x, y + 70), (x + 400, y + 35)]

    def surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill((255,0,0))
        return surf

    def draw(self, surface):
        if self.dead:
            return
        self.new_surface.set_alpha(255)
        surface.blit(self.new_surface, self.pos)
        if self.spike_hitbox:
            pygame.draw.polygon(surface, (0,0,255), self.hitbox, 2)
            pygame.draw.polygon(surface, (116,116,116), self.spike)

class Fireball():
    """Spawns from anywhere and moves in a straight line. Speeds up the higher the difficulty number."""
    def __init__(self, pos):
        # Defines position, size of the fireballs, color, and speed
        self.pos = pos
        self.size = 30
        self.age = 0
        self.life = 30
        self.color = (255, 165, 0)
        self.dead = False
        self.surf = self.surface()
        self.hitbox = (0, 0, self.size*0.8, self.size*0.8)

    def update(self, dt):
        self.age += dt
        if self.age > self.life:
            self.dead = True

    def surface(self):
        surf = pygame.Surface((self.size, self.size))
        surf.fill(0,0,0)
        return surf

    def draw(self, surface):
        if self.dead:
            return
        self.surf.set_alpha(255)
        surface.blit(self.surf, self.pos)
        pygame.draw.rect(surface, (0, 0, 255), self.hitbox, 2)
        pygame.draw.rect(surface, self.color, (0, 0, self.size, self.size))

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
        self.time = 0
        self.spikes = []
        self.birth_rate = 0
        self.spike_chance = None

    def update(self, dt):
        self._birth_spikes(dt)
        self.update_spikes(dt)

    def what_spawn_chance(self, dt):
        self.time += dt
        if self.time < 60000:
            self.spike_chance = random.randint(0,80)
        if self.time > 60000:
            self.spike_chance = random.randint(0,50)
        if self.time > 120000:
            self.spike_chance = random.randint(0,30)

    def spawn_spike(self):
        if self.spike_chance == 30:
            self.birth_rate = 1
        else:
            self.birth_rate = 0

    def _birth_spikes(self, dt):
        self.what_spawn_chance(dt)
        self.spawn_spike()
        print(self.spike_chance)
        for count in range(self.birth_rate):
            screen_height = self.screen[1]
            y = random.randrange(0, screen_height, 75)
            direction = random.choice(["left", "right"])
            if direction == "left":
                x = 0
            if direction == "right":
                x = 400
            pos = (x, y)
            spike = Spike(pos, direction)
            self.spikes.insert(0, spike)

    def update_spikes(self, dt):
        for idx, spike in enumerate(self.spikes):
            spike.update(dt)
            if spike.dead:
                del self.spikes[idx]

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
        black = pygame.Color(0,0,0)
        screen.fill(black)
        arena.update(dt)
        arena.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)
    pygame.quit()

if __name__ == "__main__":
    main()