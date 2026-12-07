import pygame
import random
import math
import sys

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
        self.hitbox_1 = None
        self.hitbox_2 = None
        self.spike = None
        self.direction = direction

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
            self.hitbox_1 = (x + 210, y + 15, 190, 45)
            self.hitbox_2 = (x + 10, y +25, 200, 25)
        if self.direction == "left":
            self.spike = [(x, y + 5), (x, y + 70), (x + 400, y + 35)]
            self.hitbox_1 = (x, y+ 15, 190, 45)
            self.hitbox_2 = (x + 190, y +25, 190, 25)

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
            self.new_surface.set_alpha(100)
        surface.blit(self.new_surface, self.pos)
        if self.spawn:
            pygame.draw.polygon(surface, (116,116,116), self.spike)


class Fireball():
    def __init__(self, pos, direction, speed):
        self.x, self.y = pos
        self.size = 30
        self.dead = False
        self.direction = direction
        self.speed = speed
        self.hitbox = (self.x + 5, self.y + 5, 20, 20)

    def update(self):
        self.update_pos()
        self.death(self.x, self.y)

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

    def death(self, x, y):
        if x < -28 or x > 800 or y < -28 or y > 600:
            self.dead = True

    def draw(self, surface):
        if self.dead:
            return
        pygame.draw.rect(surface, (255, 165, 0), (self.x, self.y, self.size, self.size))


class Crusher():
    def __init__(self, pos, life, spawn):
        self.x, self.y = pos
        self.size = 200
        self.age = 0
        self.life = life
        self.spawn = spawn
        self.dead = False
        self.no_kill = False
        self.spawn_now = False
        self.collision = False
        self.hitbox = (self.x+10,self.y+10,180,180)
        self.rect = pygame.Rect(self.hitbox)

    def update(self, dt):
        self.age += dt
        if self.age > self.life:
            self.dead = True
        if self.age > self.spawn:
            self.spawn_now = True
        if self.age > self.spawn + 750:
            self.no_kill = True
            self.collision = True
        if self.age > self.life - 90:
            self.collision = False

    def draw(self, surface):
        if self.dead:
            return
        new_surf = pygame.Surface((self.size,self.size))
        new_surf.fill((255,0,0))
        new_surf.set_alpha(100)
        surface.blit(new_surf,(self.x,self.y))
        if self.spawn_now:
            pygame.draw.rect(surface, (150,75,0), (self.x, self.y,self.size,self.size))


class LavaPit():
    def __init__(self, pos, screen):
        self.pos = pos
        self.width, self.height = screen
        self.color = (255,100,0)
        self.age = 0
        self.lava = (0,0,800,600)
        self.hitbox_1 = (0,0,800,600)
        self.hitbox_2 = (45,45,755,555)
        self.lava_line = 50
        self.line = 50
        self.indic = False
        self.spawn = False

    def update(self, diff, spawn):
        if diff == 1: 
            pass
        if diff == 2:
            self.indic = True
        if spawn == 1:
            self.spawn = True
        if diff == 3:
            self._update_lava()
        if spawn == 2:
            self._update_hitbox()

    def _update_lava(self):
        self.lava_line = 100

    def _update_hitbox(self):
        self.hitbox_1 = (0,0,800,600)
        self.hitbox_2 = (45,45,755,555)
        self.line = 100

    def draw(self, surface):
        if self.indic:
            pygame.draw.rect(surface, (255,0,0), self.hitbox_1, self.line)
        if self.spawn == True:
            pygame.draw.rect(surface, self.color, self.hitbox_1, self.line)
        

class PlayerHitbox():
    def __init__(self, pos, key_input):
        self.x, self.y = pos
        self.color = (0,255,0)
        self.size = 30
        self.lives = 3
        self.age = 0
        self.delay = 0
        self.alpha = 255
        self.fade_in = 0
        self.i_frames = 0
        self.indicator_a = 0
        self.dx = 0
        self.dy = 0
        self.hitbox = (self.x+3,self.y+3,24,24)
        self.indicator = self._indicator()
        self.surf = None
        self.inputs = key_input
        self.dashing = False
        self.collision = False
        self.hit = False
        self.dead = False
        self.delayed = False
        self.invin = False

    def update(self, dt):
        self.movement()
        self.reset_pos()
        self._collide()
        self._update_hitbox()
        self._alpha(dt)
        self.dash(dt)
        self._hit(dt)
        self.surf = self._surf()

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
        if 'crawl' in self.inputs:
            self.dx *= 0.5
            self.dy *= 0.5
        if self.dashing:
            self.dx *= 2
            self.dy *= 2
        self.x += self.dx
        self.y += self.dy

    def reset_pos(self):
        if self.x < 0:
            self.x = 0
        if self.x > 770:
            self.x = 770
        if self.y < 0:
            self.y = 0
        if self.y > 570:
            self.y = 570

    def _collide(self):
        if self.collision:
            if self.dx != 0:
                self.x -= self.dx
                self.dx = 0
            if self.dy != 0:
                self.x -= self.dy
                self.dy = 0
        if not self.collision:
            pass

    def _update_hitbox(self):
        self.hitbox = (self.x+3,self.y+3,24,24)
    
    def _alpha(self, dt):
        if not self.dashing:
            if self.invin:
                self.fade += dt
                if self.delayed:
                    self.indicator_a = 255 * (1 - ((math.sin(math.radians(self.fade*0.5)) + 1)))
                self.alpha = 255 * (1 - ((math.sin(math.radians(self.fade*0.5)) + 1)))
            if not self.invin:
                if self.delayed:
                    self.indicator_a = 255
                self.fade = 0
                self.alpha = 255

    def dash(self, dt):
        if self.delayed:
            self.is_delay(dt)
        if not self.delayed:
            self.indicator_a = 0
            self.readd_input()
            self.is_space()
            if self.dashing:
                self.age += dt

    def readd_input(self):
        for input in self.inputs:
            if input == 'space':
                self.inputs.append('space')

    def is_space(self):
        if 'dash' in self.inputs:
            self.dashing = True
            self.standing = False
            self.speed = 1
        if self.age > 2000:
            self.delayed = True
            self.age = 0
            self.speed = .5

    def is_delay(self, dt):
        self.delay += dt
        self.dashing = False
        for input in self.inputs:
            if input == 'space':
                del self.inputs[input]
        if self.delay > 12000:
            self.delayed = False
            self.delay = 0

    def _hit(self, dt):
        if self.hit:
            self.lives -= 1
            self.invin = True
        if self.invin:
            self._i_frames(dt)
        self._death()

    def _i_frames(self, dt):
        self.i_frames += dt
        self.hit = False
        if self.i_frames > 3000:
            self.invin = False
            self.i_frames = 0

    def _change_color(self):
        if self.dashing:
            self.color = (0,255,255)
        if not self.dashing:
            self.color = (0,255,0)

    def _indicator(self):
        indicator_surf = pygame.Surface((10, 10))
        indicator_surf.fill((255,0,0))
        return indicator_surf

    def _surf(self):
        new_surf = pygame.Surface((self.size, self.size))
        self._change_color()
        new_surf.fill(self.color)
        return new_surf
    
    def _death(self):
        if self.lives == 0:
            self.dead = True

    def draw(self, surface):
        if self.dead:
            return
        self.surf.set_alpha(self.alpha)
        self.indicator.set_alpha(self.indicator_a)
        surface.blit(self.surf, (self.x, self.y))
        surface.blit(self.indicator, (self.x + 10, self.y + 10))
        pygame.draw.rect(surface, (0,0,255), self.hitbox, 2)


class Arena():
    def __init__(self, screen_res):
        self.screen = screen_res
        self.color = (0,0,0)
        self.fireball_speed = None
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
        self.lava_spawn = 1
        self.player_spawn = 1
        self.obstacle_chance = None
        self.fireball_chance = None
        self.diff = 0
        self.is_lava = 0

    def update(self, dt):
        self._update_difficulty()
        self._update_obstacle_timing()
        self._birth_spikes()
        self._update_spikes(dt)
        self._birth_fireball()
        self._update_fireball()
        self._birth_crusher()
        self._update_crusher(dt)
        self._birth_lava()
        self._update_lava()
        self._spawn_player()
        self._update_player(dt)
        self._check_hitbox()

    def _update_difficulty(self):
        if self.time > 5000:
            self.diff = 1
        if self.time > 60000:
            self.diff = 2
        if self.time > 65000:
            self.is_lava = 1
        if self.time > 120000:
            self.diff = 3
        if self.time > 125000:
            self.is_lava = 2

    def _update_obstacle_timing(self):
        if self.diff == 1:
            self.obstacle_chance = random.randint(0,200)
            self.fireball_chance = random.randint(0,175)
            self.fireball_speed =  0.05
        if self.diff == 2:
            self.obstacle_chance = random.randint(0,150)
            self.fireball_chance = random.randint(0,100)
            self.life = 4000
            self.spawn = 2000
            self.fireball_speed = 0.1
        if self.diff == 3:
            self.obstacle_chance_chance = random.randint(0,75)
            self.fireball_chance = random.randint(0,40)
            self.life = 3000
            self.spawn = 1000
            self.fireball_speed = 0.5
        self.spawn_spike()
        self.spawn_crusher()
        self.spawn_fireball()

    def spawn_spike(self):
        if self.obstacle_chance == 75:
            self.spike_rate = 1
        else:
            self.spike_rate = 0

    def spawn_crusher(self):
        if self.obstacle_chance == 74:
            self.crusher_rate = 1
        else:
            self.crusher_rate = 0

    def spawn_fireball(self):
        if self.fireball_chance == 50:
            self.fireball_rate = 1
        else:
            self.fireball_rate = 0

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
        for count in range(self.lava_spawn):
            pos = (0,0)
            lava = LavaPit(pos, self.screen)
            self.lava_pit.insert(0, lava)
            if lava in self.lava_pit:
                self.lava_spawn = 0

    def _update_lava(self):
        for idx, lava in enumerate(self.lava_pit):
            lava.update(self.diff, self.is_lava)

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
            if not player.invin:
                p_rect = pygame.Rect(player.hitbox)
                self._check_spikes(player,p_rect)
                self._check_fireball(player,p_rect)
                self._check_crushers(player,p_rect)
                self._check_lava(player,p_rect)

    def _check_spikes(self, player, p_rect):
        for idx, spike in enumerate(self.spikes):
            if spike.spawn:
                rect_1 = pygame.Rect(spike.hitbox_1)
                rect_2 = pygame.Rect(spike.hitbox_2)
                if p_rect.colliderect(rect_1) or p_rect.colliderect(rect_2):
                    del self.spikes[idx]
                    player.hit = True

    def _check_fireball(self, player, p_rect):
        for idx, fireball in enumerate(self.fireballs):
            rect = pygame.Rect(fireball.hitbox)
            if p_rect.colliderect(rect):
                del self.fireballs[idx]
                player.hit = True

    def _check_crushers(self, player, p_rect):
        for idx, crusher in enumerate(self.crushers):
            if crusher.spawn_now:
                if p_rect.colliderect(crusher.rect):
                    if not crusher.no_kill:
                        player.hit = True
                    if crusher.no_kill:
                        player.hit = False
                        if crusher.collision:
                            player.collision = True
                        if not crusher.collision:
                            player.collision = False

    def _check_lava(self, player, p_rect):
        for idx, lava in enumerate(self.lava_pit):
            rect_1 = pygame.Rect(lava.hitbox_1)
            rect_2 = pygame.Rect(lava.hitbox_2)
            if lava.spawn:
                if p_rect.colliderect(rect_1):
                    if not p_rect.colliderect(rect_2):
                        player.dead = True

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


pygame.init()
resolution = (800, 600)
screen = pygame.display.set_mode(resolution)
clock = pygame.time.Clock()
arena = Arena(resolution)
font = pygame.font.SysFont("Corbel", 40)
paused = 0
running = 1

def game(time):
    state = running
    while True:
        dt = clock.tick(30)
        key_map = {pygame.K_a: 'l', pygame.K_LEFT: 'l', pygame.K_d: 'r', pygame.K_RIGHT: 'r', pygame.K_w: 'u',
           pygame.K_UP: 'u', pygame.K_s: 'd', pygame.K_DOWN: 'd', pygame.K_SPACE: 'dash', pygame.K_RSHIFT: 'crawl',
           pygame.K_LSHIFT: 'crawl'}
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.time.delay(2000)
                    sys.exit()
                key_input = key_map.get(event.key)
                if key_input in arena.key_input:
                    arena.key_input.remove(key_input)
                if key_map:
                    arena.key_input.append(key_input)
                if event.key == pygame.K_p: 
                    state = paused if state == running else running
                    if state == paused:
                        if event.key == pygame.K_u:
                            state = running
            if event.type == pygame.KEYUP:
                release_key = key_map.get(event.key)
                if release_key in arena.key_input:
                    arena.key_input.remove(release_key)
        if state == running:
            black = pygame.Color(0,0,0)
            screen.fill(black)
            time += dt
            arena.time = time
            arena.update(dt)
            arena.draw(screen)
        if state == paused:
            pause()
        pygame.display.flip()

def pause():
    screen.fill((0,0,0))
    screen.set_alpha(150)
    option = ["Paused", "Press U to unpause"]
    for i, text, in enumerate(option):
        label = font.render(text, True, (255, 255, 255))
        screen.blit(label,(330-i*95,150+i*80))

def main():
    while True:
        screen.fill((0,0,0))
        mouse = pygame.mouse.get_pos()
        easy_button = pygame.Rect(50, 250, 200, 100)
        normal_button = pygame.Rect(300, 250, 200, 100)
        hard_button = pygame.Rect(550, 250, 200, 100)
        pygame.draw.rect(screen, (0,255,0) if easy_button.collidepoint(mouse) else (150,150,150), easy_button)
        pygame.draw.rect(screen, (255,150,0) if normal_button.collidepoint(mouse) else (150,150,150), normal_button)
        pygame.draw.rect(screen, (255,0,0) if hard_button.collidepoint(mouse) else (150,150,150), hard_button)
        easy_text = font.render("Easy", True, (0,0,0))
        normal_text = font.render("Normal", True, (0,0,0))
        hard_text = font.render("Hard", True, (0,0,0))
        PoT_text = font.render("Pits of Trials", True, (255,255,255))
        screen.blit(easy_text,(115,270))
        screen.blit(normal_text,(342,270))
        screen.blit(hard_text,(615,270))
        screen.blit(PoT_text, (resolution[0]/2 - PoT_text.get_width()/2, 100))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if easy_button.collidepoint(mouse):
                    game(time=0)
                if normal_button.collidepoint(mouse):
                    game(time=60000)
                if hard_button.collidepoint(mouse):
                    game(time=120000)
        pygame.display.flip()


if __name__ == "__main__":
    main()