"""
--------------------------------------------------------------------------------
Jogo: Air Hockey Vision
Arquivo: config.py
Autor: Renato Gritti
Data: 2026-03-12
Descrição: Constantes físicas, definições de dificuldade e configurações globais.
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
"""

# Fontes (Parametrizável)
FONT_SIZE_SCORE = 40
FONT_SIZE_MSG = 60


# Identificação do Autor
AUTHOR = "Renato Gritti"

# Escolha o braço dominante: 'RIGHT' (Direito) ou 'LEFT' (Esquerdo)
DOMINANT_ARM = 'RIGHT'

# Dimensões da janela do jogo (Pygame)
WIDTH = 800
HEIGHT = 600

# Limites Visuais da Mesa (Calibrados para Table.png esticado)
MIN_X = 45
MAX_X = 755
MIN_Y = 90
MAX_Y = 550

# Configurações iniciais da Bola
BALL_RADIUS = 15
BALL_START_X = WIDTH // 2
BALL_START_Y = HEIGHT // 2

# Parâmetros da Raquete
PADDLE_RADIUS = 30
SMOOTHING_FACTOR = 0.3 # 0.1 (suave/lento) a 1.0 (rápido/instável)

# Mapeamento de marcos do MediaPipe (Pose)
# Braço Direito
RIGHT_ARM_LANDMARKS = {
    'shoulder': 12,
    'elbow': 14,
    'wrist': 16,
    'pinky': 18,
    'index': 20
}

# Braço Esquerdo
LEFT_ARM_LANDMARKS = {
    'shoulder': 11,
    'elbow': 13,
    'wrist': 15,
    'pinky': 17,
    'index': 19
}

# Constantes Físicas
BOUNCE_COEFFICIENT = 1.1 # Elasticidade (rebote)
HIT_IMPULSE_MULTIPLIER = 0.8 # O quanto da velocidade da raquete é transferida
MAX_BALL_SPEED = 20.0
MIN_BALL_SPEED = 4.0

# Cores e Estética (Air Hockey Look & Feel)
COURT_BACKGROUND = (240, 240, 240)
LINE_DARK = (50, 50, 50)
NET_COLOR = (200, 200, 200)
GOAL_COLOR = (255, 100, 100) # Cor para destacar a área do gol
COLOR_WHITE = (255, 255, 255)
COLOR_DARK_BLUE = (0, 0, 139)

# Parâmetros de Dificuldade
SPLASH_DURATION = 3000 # 3 segundos

DIFFICULTIES = {
    'NOVATO': {
        'initial_speed': 5,
        'adaptation_rate': 0.8,
        'max_speed': 10
    },
    'INTERMEDIARIO': {
        'initial_speed': 8,
        'adaptation_rate': 1.2,
        'max_speed': 15
    },
    'AVANCADO': {
        'initial_speed': 12,
        'adaptation_rate': 1.8,
        'max_speed': 22
    }
}

# Parâmetros da IA (Adversário) - Valores padrão (serão sobrescritos pela escolha do usuário)
AI_MIN_SPEED = DIFFICULTIES['NOVATO']['initial_speed']
AI_MAX_SPEED = DIFFICULTIES['NOVATO']['max_speed']
AI_ADAPTATION_RATE = DIFFICULTIES['NOVATO']['adaptation_rate']
AI_PADDLE_RADIUS = 30
GOAL_SIZE = 180
GOAL_Y_START = 210

# Regras de Jogo
SCORE_LIMIT = 5
PLAYER_SIDE = 'RIGHT' # Onde o jogador humano joga (RIGHT ou LEFT)

# Caminhos de Ativos (Assets)
IMAGE_SPLASH = "assets/Images/Splash.jpg"
IMAGE_LEVEL = "assets/Images/level.png"
IMAGE_TABLE = "assets/Images/Table.png"
IMAGE_PADDLE_AI = "assets/Images/Paddle1.png"
IMAGE_PADDLE_PLAYER = "assets/Images/Paddle2.png"
SOUND_PLAYER_HIT = "assets/sounds/player_hit.mp3"
SOUND_AI_HIT = "assets/sounds/ai_hit.mp3"
SOUND_POINT_PLAYER = "assets/sounds/goal.mp3"
SOUND_POINT_AI = "assets/sounds/ai_point.mp3"
SOUND_WIN = "assets/sounds/win.mp3"


