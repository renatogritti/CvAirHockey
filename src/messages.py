"""
--------------------------------------------------------------------------------
Jogo: Air Hockey Vision
Arquivo: messages.py
Autor: Renato Gritti
Data: 2026-03-12
Descrição: Centralização de mensagens e textos para suporte a múltiplos idiomas.
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
"""

# Geral
WINDOW_TITLE = "AirHockey Vision - Tennis Edition"
LOADING_ERROR = "Erro ao carregar"
UNEXPECTED_ERROR = "Ocorreu um erro inesperado"
SPLASH_DEFAULT = "AIRHOCKEY VISION"

# HUD e Menus
SELECT_DIFFICULTY = "ESCOLHA A DIFICULDADE"
LEVEL_LABEL = "FASE"
EXIT_KEY = "Q"
NEW_GAME_KEY = "N"

# Dificuldades
DIFF_ROOKIE = "INICIANTE"
DIFF_INTERMEDIATE = "INTERMEDIÁRIO"
DIFF_ADVANCED = "AVANÇADO"

# Eventos de Jogo
POINT_PLAYER = "GOOOOOOOOOOL!!!!!!"
POINT_AI = "PONTO PARA IA!"
WIN_PLAYER = "VOCÊ VENCEU A PARTIDA!"
WIN_AI = "IA VENCEU A PARTIDA!"

# Traduções das chaves de dificuldade (usadas no código)
DIFFICULTY_NAMES = {
    'INICIANTE': "Iniciante",
    'INTERMEDIARIO': "Intermediário",
    'AVANCADO': "Avançado"
}
