from warrior_runner.utils.constants import SHIELD, SHIELD_TYPE
from warrior_runner.components.power_ups.power_up import PowerUp


class Shield(PowerUp):
    """Lớp đại diện cho power-up Shield (Khiên)"""
    
    def __init__(self):
        # Khởi tạo shield với hình ảnh và loại tương ứng
        self.image = SHIELD
        self.type = SHIELD_TYPE
        super().__init__(self.image, self.type)