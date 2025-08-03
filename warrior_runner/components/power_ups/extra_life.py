from warrior_runner.utils.constants import HEART, DEFAULT_TYPE
from warrior_runner.components.power_ups.power_up import PowerUp


class ExtraLife(PowerUp):
    """Lớp đại diện cho power-up Extra Life (Mạng sống thêm)"""
    
    def __init__(self):
        # Khởi tạo extra life với hình ảnh trái tim
        super().__init__(HEART, DEFAULT_TYPE)