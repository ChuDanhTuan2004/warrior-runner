import pygame
import random
from pygame.sprite import Sprite

from warrior_runner.utils.constants import SCREEN_WIDTH


class PowerUp(Sprite):
    """Lớp cơ sở cho tất cả power-up trong game"""
    
    def __init__(self, image, type):
        # Khởi tạo sprite với hình ảnh và loại
        self.image = image
        self.type = type
        self.rect = self.image.get_rect()
        self.mask = pygame.mask.from_surface(self.image)
        
        # Vị trí xuất hiện ngẫu nhiên
        self.rect.x = SCREEN_WIDTH + random.randint(800, 1000)
        self.rect.y = random.randint(175, 200)
        
        # Thời gian và độ bền của power-up
        self.start_time = 0
        self.duration = random.randint(5, 10)

    def update(self, game_speed, power_ups):
        """Cập nhật vị trí power-up và xóa khi ra khỏi màn hình"""
        self.rect.x -= game_speed
        if self.rect.x < -self.rect.width:
            power_ups.pop()

    def draw(self, screen):
        """Vẽ power-up lên màn hình"""
        screen.blit(self.image, self.rect)