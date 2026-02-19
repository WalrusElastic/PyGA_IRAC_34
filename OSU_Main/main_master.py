import pygame
import math
import random
import json

# ================= CONFIG =================
WIDTH, HEIGHT = 800, 600

FPS = 60

CIRCLE_RADIUS = 40
WINDOW_300 = 0.05 
WINDOW_100 = 0.10  
WINDOW_50  = 0.15  
HIT_KEY = [pygame.K_z, pygame.K_x]
# ==========================================


class Beatmap:
    def __init__(self, path):
        with open(path, "r") as f:
            data = json.load(f)

        self.audio = data["metadata"]["audio"]
        self.approach_duration = data["metadata"].get("approach_duration", 1.5)

        self.hit_times = [obj["time"] for obj in data["hit_objects"]]
        self.index = 0  

    def get_upcoming(self, current_time):
        if self.index < len(self.hit_times):
            t = self.hit_times[self.index]

            if current_time >= t - self.approach_duration:
                self.index += 1
                return t
        return None



class HitCircle:
    def __init__(self, hit_time, approach_duration):
        self.hit_time = hit_time
        self.approach_duration = approach_duration
        self.spawn_time = hit_time - self.approach_duration
        
        self.start_radius = CIRCLE_RADIUS * 3
        self.end_radius = CIRCLE_RADIUS

        self.shrink_speed = (self.start_radius - self.end_radius) / self.approach_duration

        self.x = random.randint(CIRCLE_RADIUS, WIDTH - CIRCLE_RADIUS)
        self.y = random.randint(CIRCLE_RADIUS, HEIGHT - CIRCLE_RADIUS) 

        self.hit = False
        self.missed = False


    def is_hovered(self, mouse_x, mouse_y):
        return math.hypot(mouse_x - self.x, mouse_y - self.y) <= CIRCLE_RADIUS

    def judge(self, now):
        self.hit = True
        dt = abs(now - self.hit_time)

        if dt <= WINDOW_300:
            return 300
        elif dt <= WINDOW_100:
            return 100
        elif dt <= WINDOW_50:
            return 50
        return 0


    def update(self, now):
        if not self.hit and not self.missed:
            if now > self.hit_time + WINDOW_50:
                self.missed = True


    def draw(self, screen, now):
        elapsed = now - self.spawn_time
        current_radius = self.start_radius - self.shrink_speed * elapsed

        pygame.draw.circle(
            screen, (200, 200, 200),
            (self.x, self.y), current_radius, 3
        )
        pygame.draw.circle(
            screen, (255, 100, 100),
            (self.x, self.y), CIRCLE_RADIUS
        )
        pygame.draw.circle(
            screen, (255, 255, 255),
            (self.x, self.y), CIRCLE_RADIUS, 2
        )



class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("osu! OOP Prototype")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 32)
        
        pygame.mixer.music.load("no_title.mp3")
        pygame.mixer.music.play()

        self.hit_sound = pygame.mixer.Sound("hit.wav")
        self.miss_sound = pygame.mixer.Sound("miss.wav")
        self.hit_sound.set_volume(0.6)
        self.miss_sound.set_volume(0.4)

        self.beatmap = Beatmap("beatmap.json")
        self.circles = []
        
        self.running = True
        self.score = 0
        self.hit_attempt = None  

        self.start_ticks = pygame.time.get_ticks()
        self.current_time = 0.0

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN and event.key in HIT_KEY:
                self.hit_attempt = pygame.mouse.get_pos()

    def update(self):

        if self.hit_attempt:
            for circle in self.circles:
                if not circle.hit and not circle.missed and circle.is_hovered(*self.hit_attempt):
                    score = circle.judge(self.current_time)
                    if score > 0:
                        self.score += score
                        self.hit_sound.play()
                    else:
                        self.miss_sound.play()
                    break
            self.hit_attempt = None

        for circle in self.circles:
            circle.update(self.current_time)
            if circle.missed:
                self.miss_sound.play()

        self.circles = [
            c for c in self.circles
            if not (c.hit or c.missed)
        ]
                
        hit_time = self.beatmap.get_upcoming(self.current_time)
        if hit_time is not None:
            self.circles.append(HitCircle(hit_time, self.beatmap.approach_duration))

    def draw(self):
        self.screen.fill((20, 20, 20)) 

        for circle in self.circles:
            circle.draw(self.screen, self.current_time)

        score_text = self.font.render(
            f"Score: {self.score}", True, (255, 255, 255)
        )
        self.screen.blit(score_text, (10, 10))

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_input()
            self.update()
            self.draw()
            self.clock.tick(FPS)
            self.current_time = (pygame.time.get_ticks() - self.start_ticks) / 1000.0

        pygame.quit()


if __name__ == "__main__":
    # Start the game
    Game().run()
