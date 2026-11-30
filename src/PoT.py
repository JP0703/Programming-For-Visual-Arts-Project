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
    def __init__(self, pos, direction):
        # Defines position, size of the fireballs, color, and speed
        self.pos = pos
        self.size = 30
        self.age = 0
        self.life = 30
        self.dead = False
        self.surf = self.surface()
        self.direction = direction
        self.speed = None
        self.time = 0

    def update(self, dt, time):
        self.speed_fireball(dt, time)
        self.update_pos()

    def speed_fireball(self, dt, time):
        if time < 60000:
            self.speed = 0.05
        if time > 60000:
            self.speed = 0.1
        if time > 120000:
            self.speed = 1

    def update_pos(self):
        x, y = self.pos
        if self.direction == "down":
            y += self.speed * 30
        if self.direction == "up":
            y -= self.speed * 30
        if self.direction == "right":
            x += self.speed * 30
        if self.direction == "left":
            x -= self.speed * 30
        self.pos = (x, y)

    def surface(self):
        surf = pygame.Surface((self.size, self.size))
        surf.fill((0,0,0))
        return surf

    def draw(self, surface):
        x, y = self.pos
        if self.dead:
            return
        self.surf.set_alpha(255)
        surface.blit(self.surf, self.pos)
        pygame.draw.rect(surface, (0, 0, 255), (x, y, self.size*0.8, self.size*0.8), 2)
        pygame.draw.rect(surface, (255, 165, 0), (x, y, self.size, self.size))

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
    def __init__(self, screen_res):
        # define screen and color
        self.screen = screen_res
        self.color = (0,0,0)
        self.speed = None
        self.time = 0
        self.spikes = []
        self.fireballs = []
        self.spike_rate = 0
        self.fireball_rate = 0
        self.spike_chance = None
        self.fireball_chance = None

    def update(self, dt):
        self._update_time(dt)
        self._birth_spikes()
        self._update_spikes(dt)
        self._birth_fireball()
        self._update_fireball(dt)

    def _update_time(self, dt):
        self.time += dt

    def what_spike_chance(self):
        if self.time < 60000:
            self.spike_chance = random.randint(0,90)
        if self.time > 60000:
            self.spike_chance = random.randint(0,50)
        if self.time > 120000:
            self.spike_chance = random.randint(0,30)
        self.spawn_spike()

    def spawn_spike(self):
        if self.spike_chance == 30:
            self.spike_rate = 1
        else:
            self.spike_rate = 0

    def _birth_spikes(self):
        self.what_spike_chance()
        for count in range(self.spike_rate):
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

    def _update_spikes(self, dt):
        for idx, spike in enumerate(self.spikes):
            spike.update(dt)
            if spike.dead:
                del self.spikes[idx]

    def what_fireball_chance(self):
        if self.time < 60000:
            self.fireball_chance = random.randint(0,200)
        if self.time > 60000:
            self.fireball_chance = random.randint(0,100)
        if self.time > 120000:
            self.fireball_chance = random.randint(0,50)
        self.spawn_fireball()

    def spawn_fireball(self):
        if self.fireball_chance == 50:
            self.fireball_rate = 1
        else:
            self.fireball_rate = 0

    def _birth_fireball(self):
        self.what_fireball_chance()
        for count in range(self.fireball_rate):
            screen_width = self.screen[0]
            screen_height = self.screen[1]
            direction = random.choice(["left", "right", "up", "down"])
            if direction == "down":
                y = 0
                x = random.randrange(0, screen_width, 30)
            if direction == "up":
                y = 630
                x = random.randrange(0, screen_width, 30)
            if direction == "right":
                x = 0
                y = random.randrange(0, screen_height, 30)
            if direction == "left":
                x = 830
                y = random.randrange(0, screen_height, 30)
            pos = (x,y)
            fireball = Fireball(pos, direction)
            self.fireballs.insert(0, fireball)
        
    def _update_fireball(self, dt):
        for idx, fireball in enumerate(self.fireballs):
            fireball.update(dt, self.time)
            try:
                if self.fireballs[0].pos[1] > 630:
                    del self.fireballs[len(self.fireballs)]
                if self.fireballs[0].pos[1] < -30:
                    del self.fireballs[len(self.fireballs)]
                if self.fireballs[0].pos[0] > 830:
                    del self.fireballs[len(self.fireballs)]
                if self.fireballs[0].pos[0] < -30:
                    del self.fireballs[len(self.fireballs)]
            except IndexError:
                pass

    def draw(self, surface):
        for spike in self.spikes:
            spike.draw(surface)
        for fireball in self.fireballs:
            fireball.draw(surface)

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