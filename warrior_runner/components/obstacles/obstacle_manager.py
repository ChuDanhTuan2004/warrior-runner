import pygame
import random

from warrior_runner.components.obstacles.skeleton import Skeleton
from warrior_runner.components.obstacles.bird import Bird
from warrior_runner.components.obstacles.goblin import Goblin

from warrior_runner.utils.constants import *

INVINCIBLE_DURATION = 5

class ObstacleManager:
    """Lớp quản lý tất cả chướng ngại vật trong game"""
    def __init__(self):
        # Danh sách các chướng ngại vật hiện tại
        self.obstacles = []

    def update(self, game):
        # Thêm chướng ngại vật mới nếu không có obstacle nào trên màn hình
        if len(self.obstacles) == 0:
            random_obstacle = random.randint(0,2)

            if random_obstacle == 0:
                self.obstacles.append(Skeleton())
            elif random_obstacle == 1:
                self.obstacles.append(Bird(BIRD))
            elif random_obstacle == 2:
                self.obstacles.append(Goblin())

                # self.obstacles.append(Hole(HOLE))
                
        # Cập nhật từng obstacle và kiểm tra va chạm
        for obstacle in self.obstacles:
            obstacle.update(game.game_speed, self.obstacles)

            # Kiểm tra va chạm giữa người chơi và obstacle
            if game.player.mask.overlap(obstacle.mask,
                (obstacle.rect.x - game.player.warrior_rect.x, 
                 obstacle.rect.y - game.player.warrior_rect.y)):
                if not game.player.has_power_ups and game.lives_left > game.last_life:
                    # Nếu không có power-up, bị trừ mạng
                    game.player.take_a_hit()
                    HIT_SOUND.set_volume(0.3)
                    HIT_SOUND.play()
                    self.obstacles.remove(obstacle)
                    game.lives_left -= 1
                
                elif game.player.type == SHIELD_TYPE:
                    # Nếu có khiên, chặn obstacle và reset trạng thái
                    self.obstacles.remove(obstacle)
                    game.player.reset_warrior_state()
                
                elif game.player.type == SWORD_TYPE and isinstance(obstacle, Bird):
                    # Nếu có kiếm, chém chim
                    self.obstacles.remove(obstacle)
                    SLASH_BIRD.set_volume(0.3)
                    SLASH_BIRD.play()
                elif game.player.type == SWORD_TYPE and isinstance(obstacle, Goblin):
                    # Nếu có kiếm, chém goblin
                    self.obstacles.remove(obstacle)
                    SLASH_GOBLIN.set_volume(0.3)
                    SLASH_GOBLIN.play()
                elif game.player.type == SWORD_TYPE and isinstance(obstacle, Skeleton):
                    # Nếu có kiếm, chém skeleton
                    self.obstacles.remove(obstacle)
                    SLASH_SKELETON.set_volume(0.4)
                    SLASH_SKELETON.play()
                    game.player.reset_warrior_state()

            # Kiểm tra điều kiện game over
            if game.lives_left == game.last_life:
                game.player.die()
                GAME_OVER.set_volume(0.4)
                GAME_OVER.play()
                game.playing = False
                break

    def reset_obstacles(self):
        # Reset danh sách chướng ngại vật khi bắt đầu game mới
        self.obstacles = []

    def draw(self, screen):
        # Vẽ tất cả chướng ngại vật lên màn hình
        for obstacle in self.obstacles:
            obstacle.draw(screen) 