import random

from warrior_runner.components.obstacles.obstacle import Obstacle


class Bird(Obstacle):
    """Lớp đại diện cho chướng ngại vật chim bay"""
    def __init__(self, image):
        # Khởi tạo chim với hình ảnh và vị trí ngẫu nhiên
        self.type = 0
        super().__init__(image, self.type)
        self.rect.y = 200
        if random.random() <= 0.7:
            self.rect.y = 160  # 70% chim sẽ bay thấp hơn
        self.is_moving = random.random()  # Xác suất chim di chuyển lên/xuống
        self.up_n_down = False  # Trạng thái di chuyển lên/xuống
    
    def update(self,game_speed, obstacles):
        # Chim di chuyển lên/xuống nếu is_moving <= 0.25
        if self.is_moving <= 0.25:
            if not self.up_n_down:
                self.rect.y +=7
                if self.rect.y > 200:
                    self.up_n_down = True
            else:
                self.rect.y -=7
                if self.rect.y < 140:
                    self.up_n_down = False

        # Reset animation khi vượt quá frame
        self.type = 0 if self.type >= 15 else self.type

        # Cập nhật vị trí chim
        super().update(game_speed, obstacles)

    def draw(self, screen):
        # Vẽ chim với hiệu ứng vỗ cánh
        screen.blit(self.image[self.type // 2], self.rect)
        self.type += 1