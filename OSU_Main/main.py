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
        pass

    def judge(self, now):
        pass

    def update(self, now):
        pass

    def draw(self, screen, now):
        pass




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
        pass

    def update(self):
        pass

    def draw(self):
        pass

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
