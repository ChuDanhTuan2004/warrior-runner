import random

from warrior_runner.components.obstacles.obstacle import Obstacle
from warrior_runner.utils.constants import GOBLIN_IDLE


class Goblin(Obstacle):
    """Lớp đại diện cho chướng ngại vật goblin"""
    def __init__(self):
        # Khởi tạo goblin với hình ảnh và vị trí cố định
        self.type = 0
        super().__init__(GOBLIN_IDLE, self.type)
        self.rect.y = 100

    def update(self, game_speed, obstacles):
        # Reset animation khi vượt quá frame
        self.type = 0 if self.type >= 7 else self.type

        # Cập nhật vị trí goblin
        super().update(game_speed, obstacles)

    def draw(self, screen):
        # Vẽ goblin với hiệu ứng chuyển động
        screen.blit(self.image[self.type // 2], self.rect)
        self.type += 1