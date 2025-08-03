import pygame
import time

from warrior_runner.utils.constants import *
from warrior_runner.components.warrior import Warrior
from warrior_runner.components.obstacles.obstacle_manager import ObstacleManager
from warrior_runner.components.power_ups.power_manager import PowerUpManager


class Game:
    """Lớp chính quản lý toàn bộ game logic"""
    
    def __init__(self):
        # Khởi tạo pygame
        pygame.init()
        pygame.display.set_caption(TITLE)
        pygame.display.set_icon(GAME_WALLPAPER)

        # Thiết lập màn hình và đồng hồ
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        
        # Trạng thái game
        self.playing = False
        self.running = False
        self.game_speed = 20

        # Điểm số
        self.score = 0
        self.best_score = 0

        # Mạng sống người chơi
        self.lives_left = 3
        self.last_life = 0
        self.heart_vec = [HEARTS[0]] * 3

        # Vị trí background cho hiệu ứng parallax
        self.x_pos_bg = [0, 0, 0, 0, 0]
        self.y_pos_bg = 380

        # Khởi tạo các đối tượng game
        self.player = Warrior()
        self.obstacle_manager = ObstacleManager()
        self.power_up_manager = PowerUpManager()

    def execute(self):
        """Chạy game chính - vòng lặp menu"""
        LOOP_MENU.set_volume(0.3)
        LOOP_MENU.play(-1)
        self.running = True
        while self.running:
            if not self.playing:
                self.show_menu()

        pygame.display.quit()
        pygame.quit()

    def run(self):
        """Bắt đầu gameplay chính"""
        LOOP_MENU.fadeout(300)
        pygame.mixer.music.set_volume(0.2)
        pygame.mixer.music.play(-1)
        self.playing = True
        self.obstacle_manager.reset_obstacles()
        self.power_up_manager.reset_power_ups()
        self.reset()
        while self.playing:
            self.events()
            self.update()
            self.draw()

    def reset(self):
        """Reset trạng thái game về ban đầu"""
        self.lives_left = 3
        self.game_speed = 20
        self.score = 0

    def events(self):
        """Xử lý các sự kiện từ người dùng"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.playing = False
                self.running = False

    def update(self):
        """Cập nhật trạng thái game mỗi frame"""
        user_input = pygame.key.get_pressed()
        self.player.update(user_input)
        self.obstacle_manager.update(self)
        self.update_heart()
        self.update_score()
        self.power_up_manager.update(self)

    def update_score(self):
        """Cập nhật điểm số và tăng tốc độ game"""
        self.score += 1
        if self.score % 100 == 0:
            self.game_speed += 2
    
    def update_heart(self):
        """Cập nhật hiển thị trái tim (mạng sống)"""
        for i in range(len(self.heart_vec)):
            self.heart_vec[i] = HEARTS[0]  # Trái tim đầy
            if self.lives_left - 1 < i:
                self.heart_vec[i] = HEARTS[1]  # Trái tim rỗng

    def draw_text(self, phrase, size, position, rgb):
        """Vẽ text lên màn hình"""
        font = pygame.font.Font(FONT_STYLE, size)
        text = font.render(phrase, True, rgb)
        text_rect = text.get_rect()
        text_rect.center = position
        self.screen.blit(text, text_rect)

    def draw_score(self):
        """Vẽ điểm số lên màn hình"""
        self.screen.blit(SCORE, (0, -65))
        # Vẽ text trắng (viền)
        self.draw_text(
            f"{self.score}", 31,
            (1010, 110), (255,255,255)
            )
        # Vẽ text đen (chính)
        self.draw_text(
            f"{self.score}", 28,
            (1010, 110), (0,0,0)
            )
    
    def draw_hearts_left(self):
        """Vẽ số mạng sống còn lại"""
        for i in range(len(self.heart_vec)):
            self.screen.blit(self.heart_vec[i], (10 + i * 50,10))

    def draw_power_up_time(self):
        """Vẽ thời gian còn lại của power-up"""
        if self.player.has_power_ups:
            if self.player.extra_life:
                # Xử lý power-up mạng sống thêm
                self.player.has_power_ups = False
                self.player.type = DEFAULT_TYPE
                self.player.extra_life = False
            else:
                # Hiển thị thời gian còn lại của power-up
                time_to_show = round((self.player.power_up_time - pygame.time.get_ticks()) / 1000, 2)

                if time_to_show >= 0:
                    self.draw_text(
                        f"{self.player.type.capitalize()} for {time_to_show} seconds", 16,
                        (550, 50), (0,0,0)
                    )
                else:
                    # Hết thời gian power-up
                    self.player.has_power_ups = False
                    self.player.type = DEFAULT_TYPE

    def draw(self):
        """Vẽ toàn bộ game lên màn hình"""
        self.clock.tick(FPS)
        self.screen.fill((174, 222, 203))  # Màu nền
        self.draw_background()
        self.draw_floor()
        self.player.draw(self.screen)
        self.obstacle_manager.draw(self.screen)
        self.draw_score()
        self.draw_hearts_left()
        self.draw_power_up_time()
        self.power_up_manager.draw(self.screen)
        pygame.display.update()
        pygame.display.flip()

    def draw_floor(self):
        """Vẽ sàn game với hiệu ứng parallax"""
        self.parallax(BG, 0, 1, 12)

    def draw_background(self):
        """Vẽ background với hiệu ứng parallax nhiều lớp"""
        self.parallax(PLX_1, 1, 0.075, -50)  # Lớp xa nhất
        self.parallax(PLX_2, 2, 0.15, -50)   # Lớp thứ 2
        self.parallax(PLX_3, 3, 0.3, -50)    # Lớp thứ 3
        self.parallax(PLX_4, 4, 0.6,-50)     # Lớp gần nhất

    def parallax(self, image, bg_index, speed, y_pos=0):
        """Tạo hiệu ứng parallax cho background"""
        x_pos = self.x_pos_bg[bg_index]
        image_width = image.get_width()
        
        # Vẽ 2 ảnh liên tiếp để tạo hiệu ứng vô tận
        self.screen.blit(image, (x_pos, y_pos))
        self.screen.blit(image, (image_width + x_pos, y_pos))
        
        # Reset vị trí khi ảnh đầu tiên đã di chuyển hết ra ngoài
        if x_pos <= -image_width:
            self.screen.blit(image, (image_width + x_pos, y_pos))
            x_pos = 0
            
        # Di chuyển background theo tốc độ game
        x_pos -= self.game_speed * speed
        self.x_pos_bg[bg_index] = x_pos

    def handle_events_on_menu(self):
        """Xử lý sự kiện khi ở menu"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.playing = False
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self.run()

    def show_menu(self):
        """Hiển thị menu chính hoặc màn hình game over"""
        half_screen_height = SCREEN_HEIGHT // 2
        half_screen_width = SCREEN_WIDTH // 2

        # Cập nhật điểm cao nhất
        if self.score > self.best_score:
            self.best_score = self.score

        if self.lives_left == 3:
            # Hiển thị màn hình bắt đầu
            self.screen.blit(START_SCREEN, (0,0))
            self.screen.blit(GAME_TITLE, (0,0))

            self.draw_text(
                "Press any key to start", 22,
                (half_screen_width, half_screen_height + 60), (0,0,0)
                )
        elif self.lives_left == self.last_life:
            # Hiển thị màn hình game over
            pygame.mixer.music.fadeout(500)
            self.screen.blit(SKULL, (half_screen_width - 45, half_screen_height - 140))    
            self.draw_text(
                "Press any key to Restart", 22,
                (half_screen_width, half_screen_height), (0,0,0)
                )
            self.draw_text(
                f"Score: {self.score}", 22,
                (half_screen_width, half_screen_height + 40), (0,0,0)
                )
            self.draw_text(
                f"Best Score: {self.best_score}", 22,
                (half_screen_width, half_screen_height + 75), (0,0,0)
                )

        pygame.display.flip()

        self.handle_events_on_menu()