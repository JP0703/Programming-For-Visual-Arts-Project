import pygame
import random

class Spike():
    def __init__(self, pos, direction, life, spawn):
        self.pos = pos
        self.size = (400, 75)
        self.age = 0
        self.end = life
        self.spawn_now = spawn
        self.dead = False
        self.spawn = False
        self.new_surface = self.surface()
        self.hitbox = (800,0,0,0)
        self.spike = []
        self.direction = direction
        self.hitbox_rect = pygame.Rect(self.hitbox)

    def update(self, dt):
        self.age += dt
        if self.age > self.end:
            self.dead = True
        if self.age > self.spawn_now:
            self.spawn = True
        self.update_direction()

    def update_direction(self):
        x, y = self.pos
        if self.direction == "right":
            self.spike = [(x, y + 35), (x + 400, y + 5), (x + 400, y + 70)]
        if self.direction == "left":
            self.spike = [(x, y + 5), (x, y + 70), (x + 400, y + 35)]

    def surface(self):
        surf = pygame.Surface((self.size[0], self.size[1]))
        surf.fill((255,0,0))
        return surf

    def draw(self, surface):
        if self.dead:
            return
        if self.spawn:
            self.new_surface.set_alpha(0)
        else:
            self.new_surface.set_alpha(255)
        surface.blit(self.new_surface, self.pos)
        if self.spawn:
            self.hitbox = (self.pos[0] + 10, self.pos[1]+ 20, 380, 35)
            self.hitbox_rect = pygame.Rect(self.hitbox)
            pygame.draw.polygon(surface, (116,116,116), self.spike)
            pygame.draw.rect(surface, (0,0,255), self.hitbox, 2)


class Fireball():
    def __init__(self, pos, direction, speed):
        self.x, self.y = pos
        self.size = 30
        self.dead = False
        self.direction = direction
        self.speed = speed
        self.hitbox = (self.x + 5, self.y + 5, 20, 20)
        self.hitbox_rect = pygame.Rect(self.hitbox)

    def update(self):
        self.update_pos()
        self.hitbox_rect = pygame.Rect(self.hitbox)

    def update_pos(self):
        if self.direction == "down":
            self.y += self.speed * 30
        if self.direction == "up":
            self.y -= self.speed * 30
        if self.direction == "right":
            self.x += self.speed * 30
        if self.direction == "left":
            self.x -= self.speed * 30
        self.hitbox = (self.x + 5, self.y + 5, 20, 20)
        self.death(self.x, self.y)

    def death(self, x, y):
        if x < -28 or x > 800 or y < -28 or y > 600:
            self.dead = True

    def draw(self, surface):
        if self.dead:
            return
        pygame.draw.rect(surface, (255, 165, 0), (self.x, self.y, self.size, self.size))
        pygame.draw.rect(surface, (0, 0, 255), self.hitbox, 2)


class Crusher():
    def __init__(self, pos, life, spawn):
        self.x, self.y = pos
        self.size = 200
        self.age = 0
        self.life = life
        self.spawn = spawn
        self.dead = False
        self.spawn_now = False
        self.hitbox = (-1,601,1,1)
        self.hitbox_rect = pygame.Rect(self.hitbox)
        self.no_kill = False

    def update(self, dt):
        self.age += dt
        if self.age > self.life:
            self.dead = True
        if self.age > self.spawn:
            self.spawn_now = True
        self.update_hitbox()
        self.update_killbox()
        self.hitbox_rect = pygame.Rect(self.hitbox)

    def update_hitbox(self):
        if self.spawn_now:
            self.hitbox = (self.x+5,self.y+5,190,190)
        if self.no_kill:
            self.hitbox = (-1,601,1,1)

    def update_killbox(self):
        if self.age > (self.spawn + 700):
            self.no_kill = True

    def draw(self, surface):
        if self.dead:
            return
        pygame.draw.rect(surface, (255,0,0), (self.x,self.y,self.size,self.size))
        if self.spawn_now:
            pygame.draw.rect(surface, (150,75,0), (self.x, self.y,self.size,self.size))
            pygame.draw.rect(surface, (0,0,255), self.hitbox, 2)


class LavaPit():
    def __init__(self, pos, screen, number):
        self.width = screen[0]
        self.height = screen[1]
        self.pos = pos
        self.color = (255,100,0)
        self.age = 0
        self.time = number
        self.spawn = False
        self.hitbox_1 = (0,0,800,55)
        self.hitbox_2 = (0,0,55,600)
        self.hitbox_3 = (0,545,800,55)
        self.hitbox_4 = (745,0,55,600)
        self.hit_rect_1 = pygame.Rect(self.hitbox_1)
        self.hit_rect_2 = pygame.Rect(self.hitbox_2)
        self.hit_rect_3 = pygame.Rect(self.hitbox_3)
        self.hit_rect_4 = pygame.Rect(self.hitbox_4) 
        self.line = 50

    def update(self, diff):
        if diff == 'h':
            self.spawn = True
            self.line = 100
            self.update_hitbox()

    def update_hitbox(self):
        self.hitbox_1 = (0, 0, 800, 95)
        self.hitbox_2 = (0, 0, 95, 600)
        self.hitbox_3 = (0, 505, 800, 95)
        self.hitbox_4 = (705, 0, 95, 600)
        self.hit_rect_1 = pygame.Rect(self.hitbox_1)
        self.hit_rect_2 = pygame.Rect(self.hitbox_2)
        self.hit_rect_3 = pygame.Rect(self.hitbox_3)
        self.hit_rect_4 = pygame.Rect(self.hitbox_4) 

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, (0,0,800,600), self.line)
        pygame.draw.rect(surface, (0,0,255), self.hitbox_1, 2)
        pygame.draw.rect(surface, (0,0,255), self.hitbox_2, 2)
        pygame.draw.rect(surface, (0,0,255), self.hitbox_3, 2)
        pygame.draw.rect(surface, (0,0,255), self.hitbox_4, 2)


class PlayerHitbox():
    def __init__(self, pos, key_input):
        self.x = pos[0]
        self.y = pos[1]
        self.color = (0,255,0)
        self.size = 30
        self.lives = 3
        self.age = 0
        self.i_frames = 0
        self.hitbox = (self.x + 3, self.y + 3, 24, 24)
        self.hitbox_rect = pygame.Rect(self.hitbox)
        self.speed = .5
        self.inputs = key_input
        self.dashing = False
        self.crawling = False
        self.standing = True
        self.hit = False
        self.dead = False
        self.damage = False
        self.dx = None
        self.dy = None

    def update(self, dt):
        self.movement()
        self.walking()
        self.reset_pos()
        self.dash(dt)
        self.crawl()
        self._hit(dt)
        self.hitbox_rect = pygame.Rect(self.hitbox)

    def walking(self):
        self.x += self.dx*self.speed
        self.y += self.dy*self.speed
        if self.dashing:
            self.x += self.dx
            self.y += self.dy
   
    def movement(self):
        self.dx = 0
        self.dy = 0
        if 'l' in self.inputs:
            self.dx = -10
        if 'r' in self.inputs:
            self.dx = 10
        if 'u' in self.inputs:
            self.dy = -10
        if 'd' in self.inputs:
            self.dy = 10

    def reset_pos(self):
        if self.x < 0:
            self.x = 0
        if self.x > 770:
            self.x = 770
        if self.y < 0:
            self.y = 0
        if self.y > 570:
            self.y = 570

    def dash(self, dt):
        self.is_space()
        if self.dashing:
            self.hitbox = (-30,-30,25,25)
            self.age += dt
        else:
            self.hitbox = (self.x+2.5,self.y+2.5,25,25)

    def crawl(self):
        self.is_shift()
        if self.crawling:
            self.speed = .25
        else:
            self.speed = .5

    def is_space(self):
        if 'dash' in self.inputs:
            self.dashing = True
            self.standing = False
            self.speed = 1
        if self.age > 1500:
            self.dashing =  False
            self.standing = True
            self.age = 0
            self.speed = .5

    def is_shift(self):
        if 'shift' in self.inputs:
            self.crawling = True
        else:
            self.crawling = False

    def _hit(self, dt):
        if self.hit:
            self.lives -= 1
            self.damage = True
        if self.damage:
            self.hit = False
            self._i_frames(dt)
        if self.lives == 0:
            self.dead = True

    def _i_frames(self, dt):
        self.i_frames += dt
        self.color = (0,0,255)
        self.hitbox = (-30,-30,25,25)
        if self.i_frames > 3000:
            self.damage = False
            self.hitbox = (self.x+2.5,self.y+2.5,25,25)
            self.color = (0,255,0)
            self.i_frames = 0

    def draw(self, surface):
        if self.dead:
            return
        pygame.draw.rect(surface, self.color, (self.x, self.y, self.size, self.size))
        pygame.draw.rect(surface, (0,0,255), self.hitbox, 2)


class Arena():
    def __init__(self, screen_res):
        self.screen = screen_res
        self.fireball_speed = 0
        self.time = 0
        self.life = 5000
        self.spawn = 3000
        self.spikes = []
        self.fireballs = []
        self.crushers = []
        self.lava_pit = []
        self.player_sprite = []
        self.key_input = []
        self.spike_rate = 0
        self.fireball_rate = 0
        self.crusher_rate = 0
        self.player_spawn = 1
        self.obstacle_chance = 0
        self.fireball_chance = 0
        self.diff = ''

    def update(self, dt):
        self._update_difficulty(dt)
        self._update_obstacle_timing()
        self._birth_spikes()
        self._update_spikes(dt)
        self._birth_fireball()
        self._update_fireball()
        self._birth_crusher()
        self._update_crusher(dt)
        self._update_lava()
        self._birth_lava()
        self._spawn_player()
        self._update_player(dt)
        self._check_hitbox()

    def _update_difficulty(self, dt):
        self.time += dt
        if self.time > 5000:
            self.diff = 'e'
        if self.time > 60000:
            self.diff = 'n'
        if self.time > 120000:
            self.diff = 'h'

    def _update_obstacle_timing(self):
        if self.diff == 'e':
            self.obstacle_chance = random.randint(0,350)
            self.fireball_chance = random.randint(0,200)
            self.fireball_speed =  0.05
        if self.diff == 'n':
            self.obstacle_chance = random.randint(0,250)
            self.fireball_chance = random.randint(0,100)
            self.life = 4000
            self.spawn = 2000
            self.fireball_speed = 0.1
        if self.diff == 'h':
            self.obstacle_chance_chance = random.randint(0,150)
            self.fireball_chance = random.randint(0,50)
            self.life = 3000
            self.spawn = 1000
            self.fireball_speed = 0.5
        self.spawn_spike()
        self.spawn_crusher()
        self.spawn_fireball()

    def spawn_spike(self):
        if self.obstacle_chance == 150:
            self.spike_rate = 1
        else:
            self.spike_rate = 0

    def spawn_crusher(self):
        if self.obstacle_chance == 149:
            self.crusher_rate = 1
        else:
            self.crusher_rate = 0

    def _birth_spikes(self):
        for count in range(self.spike_rate):
            y = random.randrange(0, 525, 75)
            direction = random.choice(["left", "right"])
            if direction == "left":
                x = 0
            if direction == "right":
                x = 400
            pos = (x, y)
            spike = Spike(pos, direction, self.life, self.spawn)
            self.spikes.insert(0, spike)

    def _update_spikes(self, dt):
        for idx, spike in enumerate(self.spikes):
            spike.update(dt)
            if spike.dead:
                del self.spikes[idx]

    def spawn_fireball(self):
        if self.fireball_chance == 50:
            self.fireball_rate = 1
        else:
            self.fireball_rate = 0

    def _birth_fireball(self):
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
            fireball = Fireball(pos, direction, self.fireball_speed)
            self.fireballs.insert(0, fireball)
        
    def _update_fireball(self):
        for idx, fireball in enumerate(self.fireballs):
            fireball.update()
            if fireball.dead:
                del self.fireballs[idx]

    def _birth_crusher(self):
        for count in range(self.crusher_rate):
            x = random.randrange(0, 600, 50)
            y = random.randrange(0, 400, 50)
            pos = (x, y)
            crusher = Crusher(pos, self.life, self.spawn)
            self.crushers.insert(0, crusher)

    def _update_crusher(self, dt):
        for idx, crusher in enumerate(self.crushers):
            crusher.update(dt)
            if crusher.dead:
                del self.crushers[idx]

    def _birth_lava(self):
        if self.diff == 'n':
            pos = (0,0)
            number = 120000
            lava = LavaPit(pos, self.screen, number)
            self.lava_pit.insert(0, lava)

    def _update_lava(self):
        for idx, lava in enumerate(self.lava_pit):
            lava.update(self.diff)

    def _spawn_player(self):
        for count in range(self.player_spawn):
            pos = (370, 270)
            player = PlayerHitbox(pos,self.key_input)
            self.player_sprite.insert(0, player)
            if player in self.player_sprite:
                self.player_spawn = 0 

    def _update_player(self, dt):
        for idx, player in enumerate(self.player_sprite):
            player.update(dt)

    def _check_hitbox(self):
        for idx, player in enumerate(self.player_sprite):
            for idx, spike in enumerate(self.spikes):
                if spike.hitbox_rect.colliderect(player.hitbox_rect):
                    del self.spikes[idx]
                    player.hit = True
            for idx, crusher in enumerate(self.crushers):
                if crusher.hitbox_rect.colliderect(player.hitbox_rect):
                    del self.crushers[idx]
                    player.hit = True
            for idx, fireball in enumerate(self.fireballs):
                if fireball.hitbox_rect.colliderect(player.hitbox_rect):
                    del self.fireballs[idx]
                    player.hit = True
            for idx, lava in enumerate(self.lava_pit):
                if (lava.hit_rect_1.colliderect(player.hitbox_rect) or lava.hit_rect_1.colliderect(player.hitbox_rect)
                or lava.hit_rect_1.colliderect(player.hitbox_rect) or lava.hit_rect_1.colliderect(player.hitbox_rect)):
                    player.hit = True

    def draw(self, surface):
        pygame.draw.rect(surface, (75, 35, 0), (0,0,800,600))
        for lava in self.lava_pit:
            lava.draw(surface)
        for crusher in self.crushers:
            crusher.draw(surface)
        for spike in self.spikes:
            spike.draw(surface)
        for fireball in self.fireballs:
            fireball.draw(surface)
        for player in self.player_sprite:
            player.draw(surface)


def main():
    pygame.init()
    resolution = (800, 600)
    screen = pygame.display.set_mode(resolution)
    pygame.display.set_caption("Pit of Trials Game")
    clock = pygame.time.Clock()
    dt = 0
    key_map = {pygame.K_a: 'l', pygame.K_LEFT: 'l', pygame.K_d: 'r', pygame.K_RIGHT: 'r', pygame.K_w: 'u',
               pygame.K_UP: 'u', pygame.K_s: 'd', pygame.K_DOWN: 'd', pygame.K_SPACE: 'dash', pygame.K_LSHIFT: 'shift',
               pygame.K_RSHIFT: 'shift'}
    arena = Arena(resolution)
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.time.delay(2000)
                    running = False
                key_input = key_map.get(event.key)
                if key_input in arena.key_input:
                    arena.key_input.remove(key_input)
                if key_map:
                    arena.key_input.append(key_input)
            if event.type == pygame.KEYUP:
                release_key = key_map.get(event.key)
                if release_key in arena.key_input:
                    arena.key_input.remove(release_key)
        black = pygame.Color(0,0,0)
        screen.fill(black)
        arena.update(dt)
        arena.draw(screen)
        pygame.display.flip()
        dt = clock.tick(30)
    pygame.quit()


if __name__ == "__main__":
    main()