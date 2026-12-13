import pygame
import random
import time

class Game:

    def __init__(self) -> None:
        pygame.init()
        self.geo = (800, 600)
        self.screen = pygame.display.set_mode(self.geo)
        pygame.display.set_caption("FNAF: Last Night")
        clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Consolas", 24)
        self.sprites = {}
        self.bg_color = (30, 30, 30)

        # Create sprites once BEFORE the game loop starts
        self.make_box(0, 0, 1, 1, "mouse", self.bg_color)
        self.make_box(400, 300, 50, 50, "sprite", (255, 0, 0))

        # Set a custom timer to update the mouse sprite every 1000ms (1 second)
        UPDATE_MOUSE_EVENT = pygame.event.custom_type()
        pygame.time.set_timer(UPDATE_MOUSE_EVENT, 1000)

        start_ticks = pygame.time.get_ticks()
        running = True
        seconds_per_hour = 90
        hours = [12, 1, 2, 3, 4, 5, 6]
        max_game_minutes = (len(hours) - 1) * 60  # 360 in-game minutes total

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if self.check_clicked("sprite", event):
                    self.sprites.get("sprite")[random.randint(0, 2)] = random.randint(0, 255)
                
                
                # Overwrite the mouse sprite every second
                
            mx, my = pygame.mouse.get_pos()
            self.make_box(mx, my, 1, 1, "mouse", self.bg_color)
                    
            # Test overlap with the red box
            #print(self.all_overlapping("mouse"))

            # 1. Scale real elapsed time into in-game minutes (60 game mins per 90 real secs)
            elapsed_real_seconds = (pygame.time.get_ticks() - start_ticks) / 1000.0
            total_game_minutes = int((elapsed_real_seconds / seconds_per_hour) * 60)

            # 2. Stop at 6:00 AM (360 game minutes)
            if total_game_minutes >= max_game_minutes:
                total_game_minutes = max_game_minutes
                running = False  # Or trigger your 6 AM win screen here

            # 3. Extract the current hour and minute (00-59)
            hour_index = total_game_minutes // 60
            current_hour = hours[hour_index]
            current_minute = total_game_minutes % 60
            timer_string = f"{current_hour}:{current_minute:02d} AM"

            # 4. Render the updated text BEFORE drawing it
            self.timer_text = self.font.render(timer_string, True, (255, 255, 255))
            self.text_rect = self.timer_text.get_rect(topleft=(20, 20))
            
            self.screen.fill(self.bg_color)
            self.render_sprites()
            self.screen.blit(self.timer_text, self.text_rect)
            
            pygame.display.flip()
            clock.tick(30)

        pygame.quit()

    def make_box(self, x: int = 400, y: int = 300, width: int = 50, height: int = 50, name: str = "sprite", color: tuple = (255, 255, 255)):
        self.sprites[name] = {
            "coords": (x, y),
            "geometry": (width, height),
            "hitbox": (width, height) if name == "mouse" else (width + width / 10, height + height / 10),
            "color": color
        }

    def draw(self, sprite: dict):
        if not sprite: return None
        x, y = sprite.get("coords")
        width, height = sprite.get("geometry")
        rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(self.screen, sprite.get("color"), rect)
        return rect

    def render_sprites(self):
        for sprite in self.sprites.values():
            self.draw(sprite)

    def check_overlap(self, sprite1, sprite2):
        if sprite1 not in self.sprites or sprite2 not in self.sprites:
            return False

        x1, y1 = self.sprites[sprite1]["coords"]
        w1, h1 = self.sprites[sprite1]["hitbox"]

        x2, y2 = self.sprites[sprite2]["coords"]
        w2, h2 = self.sprites[sprite2]["hitbox"]

        return (
            x1 < x2 + w2 and
            x1 + w1 > x2 and
            y1 < y2 + h2 and
            y1 + h1 > y2
        )
    def all_overlapping(self, box):
        overlapping = []
        for sprite in self.sprites.keys():
            if sprite == box: continue
            if self.check_overlap(box, sprite):
                overlapping.append(sprite)
        return overlapping
    def clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = event.pos
            self.make_box(mx, my, 1, 1, "mouse", self.bg_color)
            return self.all_overlapping("mouse")
        return []

    def check_clicked(self, sprite, event):
        return sprite in self.clicked(event)

if __name__ == "__main__":
    Game()
