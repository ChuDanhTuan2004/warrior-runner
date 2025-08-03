import pygame
from pygame.sprite import Sprite

from warrior_runner.utils.constants import SCREEN_WIDTH


class Obstacle(Sprite):
    """Lớp cơ sở cho tất cả chướng ngại vật"""
    def __init__(self, image, type):
        # Khởi tạo obstacle với hình ảnh và loại
        self.image = image
        self.type = type
        self.rect = self.image[self.type].get_rect()
        self.mask = pygame.mask.from_surface(self.image[0])
        self.rect.x = SCREEN_WIDTH

    def update(self, game_speed, obstacles):
        # Di chuyển obstacle sang trái theo tốc độ game
        self.rect.x -= game_speed

        # Xóa obstacle khi ra khỏi màn hình
        if self.rect.x < -self.rect.width:
            obstacles.pop()

    def draw(self, screen):
        # Vẽ obstacle lên màn hình
        screen.blit(self.image[self.type], self.rect)