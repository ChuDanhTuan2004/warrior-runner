import pygame
import os

# Khởi tạo pygame mixer và display
pygame.mixer.init()
pygame.display.init()


# Hằng số toàn cục
TITLE = "Warrior Runner"
SCREEN_HEIGHT = 600
SCREEN_WIDTH = 1100
FPS = 30
IMG_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
FONT_STYLE = "warrior_runner/assets/Fonts/m42.ttf"
pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Tài nguyên âm thanh
LOOP_GAME = pygame.mixer.music.load("warrior_runner/assets/Musics/loop_game.mp3")  # Nhạc nền game
LOOP_MENU = pygame.mixer.Sound("warrior_runner/assets/Musics/loop_menu.mp3")  # Nhạc nền menu
JUMP_SOUND = pygame.mixer.Sound("warrior_runner/assets/Musics/jumpSound.mp3")  # Âm thanh nhảy
HIT_SOUND = pygame.mixer.Sound("warrior_runner/assets/Musics/hitSound.mp3")  # Âm thanh bị đánh
SLASH_GOBLIN = pygame.mixer.Sound("warrior_runner/assets/Musics/slashGoblin.wav")  # Âm thanh chém goblin
SLASH_BIRD = pygame.mixer.Sound("warrior_runner/assets/Musics/slashBird.wav")  # Âm thanh chém chim
SLASH_SKELETON = pygame.mixer.Sound("warrior_runner/assets/Musics/slashSkeleton.wav")  # Âm thanh chém skeleton
GAME_OVER = pygame.mixer.Sound("warrior_runner/assets/Musics/gameOverHit.wav")  # Âm thanh game over
LIFE_UP = pygame.mixer.Sound("warrior_runner/assets/Musics/lifeUp.wav")  # Âm thanh nhận mạng thêm

# Hằng số Animation
DEAD = pygame.image.load(os.path.join(IMG_DIR, "Character/char_dead/dead.png")).convert_alpha()  # Sprite chết

# Sprite chạy mặc định
RUNNING = [
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_run/sprite_0.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_run/sprite_1.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_run/sprite_2.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_run/sprite_3.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_run/sprite_4.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_run/sprite_5.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_run/sprite_6.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_run/sprite_7.png")).convert_alpha()
]

# Sprite bóng đổ
SHADOW = [
    pygame.image.load(os.path.join(IMG_DIR, "Character/Shadow/shadow_0.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/Shadow/shadow_1.png")).convert_alpha(),
]

# Sprite chạy với khiên
RUNNING_SHIELD = [
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_run/shieldRun_0.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_run/shieldRun_1.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_run/shieldRun_2.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_run/shieldRun_3.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_run/shieldRun_4.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_run/shieldRun_5.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_run/shieldRun_6.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_run/shieldRun_7.png")).convert_alpha()
]

# Sprite chạy với kiếm (tấn công)
RUNNING_SWORD = [
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_attack/Warrior_Dash-Attack_1.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_attack/Warrior_Dash-Attack_2.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_attack/Warrior_Dash-Attack_3.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_attack/Warrior_Dash-Attack_4.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_attack/Warrior_Dash-Attack_7.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_attack/Warrior_Dash-Attack_8.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_attack/Warrior_Dash-Attack_9.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_attack/Warrior_Dash-Attack_10.png")).convert_alpha(),
]

# Sprite nhảy
JUMPING = [
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_jump/Warrior_Jump_1.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_jump/Warrior_Jump_2.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_jump/Warrior_Jump_3.png")).convert_alpha(),
    ]

# Sprite rơi
FALLING = [
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_fall/Warrior_Fall_1.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_fall/Warrior_Fall_2.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_fall/Warrior_Fall_3.png")).convert_alpha(),
]

# Sprite rơi với khiên
FALLING_SHIELD = [
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_fall/shieldFall_0.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_fall/shieldFall_1.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_fall/shieldFall_2.png")).convert_alpha(),
]

# Sprite bị đánh
HURT = pygame.image.load(os.path.join(IMG_DIR, "Character\char_hurt\Warrior-hit_0.png")).convert_alpha()

# Sprite nhảy với khiên
JUMPING_SHIELD = [
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_jump/shieldJump_0.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_jump/shieldJump_1.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_jump/shieldJump_2.png")).convert_alpha(),
    ]

# Sprite cúi xuống
DUCKING = [
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_slide/Warrior-Slide_1.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_slide/Warrior-Slide_2.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_slide/Warrior-Slide_3.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_slide/Warrior-Slide_4.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/char_slide/Warrior-Slide_5.png")).convert_alpha()
    ]

# Sprite cúi xuống với khiên
DUCKING_SHIELD = [
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_slide/shieldSlide_0.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_slide/shieldSlide_1.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Character/shield_slide/shieldSlide_2.png")).convert_alpha(),
]

# Sprite chướng ngại vật - Chim
BIRD = [
    pygame.image.load(os.path.join(IMG_DIR, "Bird/Bird0.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Bird/Bird1.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Bird/Bird2.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Bird/Bird3.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Bird/Bird4.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Bird/Bird5.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Bird/Bird6.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Bird/Bird7.png")).convert_alpha(),
]

# Sprite chướng ngại vật - Goblin
GOBLIN_IDLE = [
    pygame.image.load(os.path.join(IMG_DIR, "Goblin/goblin_0.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Goblin/goblin_1.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Goblin/goblin_2.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Goblin/goblin_3.png")).convert_alpha(),
]

# Sprite chướng ngại vật - Skeleton
SKELETON_IDLE = [
    pygame.image.load(os.path.join(IMG_DIR, "Skeleton/skeleton_0.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Skeleton/skeleton_1.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Skeleton/skeleton_2.png")).convert_alpha(),
    pygame.image.load(os.path.join(IMG_DIR, "Skeleton/skeleton_3.png")).convert_alpha(),
]

# Sprite đối tượng khác
CLOUD = pygame.image.load(os.path.join(IMG_DIR, 'Other/Cloud.png')).convert_alpha()  # Mây
SHIELD = pygame.image.load(os.path.join(IMG_DIR, 'Other/shield.png')).convert_alpha()  # Khiên
SWORD = pygame.image.load(os.path.join(IMG_DIR, 'Other/hammer.png')).convert_alpha()  # Kiếm

# Sprite background
BG = pygame.image.load(os.path.join(IMG_DIR, 'Parallax_BG/floor.png')).convert_alpha()  # Sàn

# Sprite parallax background (hiệu ứng độ sâu)
PLX_1 = pygame.image.load(os.path.join(IMG_DIR, 'Parallax_BG/plx-1.png')).convert_alpha()  # Lớp nền 1
PLX_2 = pygame.image.load(os.path.join(IMG_DIR, 'Parallax_BG/plx-2.png')).convert_alpha()  # Lớp nền 2
PLX_3 = pygame.image.load(os.path.join(IMG_DIR, 'Parallax_BG/plx-3.png')).convert_alpha()  # Lớp nền 3
PLX_4 = pygame.image.load(os.path.join(IMG_DIR, 'Parallax_BG/plx-4.png')).convert_alpha()  # Lớp nền 4

# Sprite trái tim (mạng sống thêm)
HEART = pygame.image.load(os.path.join(IMG_DIR, 'Other/SmallHeart.png')).convert_alpha()

# Loại power-up
DEFAULT_TYPE = "default"  # Mặc định
SHIELD_TYPE = "shield"    # Khiên
SWORD_TYPE = "sword"      # Kiếm

# Tài nguyên giao diện
SCORE = pygame.image.load(os.path.join(IMG_DIR, 'Interface/Score.png')).convert_alpha()  # Khung điểm
HEARTS = [
    pygame.image.load(os.path.join(IMG_DIR, 'Interface/HeartsFull.png')).convert_alpha(),   # Trái tim đầy
    pygame.image.load(os.path.join(IMG_DIR, 'Interface/HeartsEmpty.png')).convert_alpha()  # Trái tim rỗng
]

# Giao diện menu và game over
START_SCREEN = pygame.image.load(os.path.join(IMG_DIR, 'Interface/StartScreen.png')).convert_alpha()  # Màn hình bắt đầu
GAME_TITLE = pygame.image.load(os.path.join(IMG_DIR, 'Interface/GameTittle.png')).convert_alpha()  # Tiêu đề game
SKULL = pygame.image.load(os.path.join(IMG_DIR, "Interface/DeathScreen.png")).convert_alpha()  # Màn hình chết
GAME_WALLPAPER = pygame.image.load(os.path.join(IMG_DIR, "GameWallpape.png")).convert_alpha()  # Hình nền game