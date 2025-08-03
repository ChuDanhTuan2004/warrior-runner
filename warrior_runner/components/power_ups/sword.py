from warrior_runner.utils.constants import SWORD, SWORD_TYPE
from warrior_runner.components.power_ups.power_up import PowerUp


class Sword(PowerUp):
    """Lớp đại diện cho power-up Sword (Kiếm)"""
    
    def __init__(self):
        # Khởi tạo sword với hình ảnh và loại tương ứng
        self.image = SWORD
        self.type = SWORD_TYPE
        super().__init__(self.image, self.type)