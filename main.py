"""
--------------------------------------------------------------------------------
Jogo: Air Hockey Vision
Arquivo: main.py
Autor: Renato Gritti
Data: 2026-03-12
Descrição: Ponto de entrada, gerenciamento de menus, loop principal e orquestração.
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
"""


import pygame
import config
from src import messages
from src.vision import VisionTracker
from src.game_logic import GameManager
from src.renderer import Renderer

def main():
    """
    Função principal que inicializa os módulos e executa o game loop.
    Controla o fluxo de dados entre VisionTracker, GameManager e Renderer.
    """
    pygame.init()
    screen = pygame.display.set_mode((config.WIDTH, config.HEIGHT))
    pygame.display.set_caption(messages.WINDOW_TITLE)
    
    # Inicialização dos módulos
    tracker = VisionTracker()
    game = GameManager()
    renderer = Renderer(screen)
    
    # 1. Splash Screen (3 segundos configuráveis)
    if not renderer.draw_splash():
        tracker.release()
        pygame.quit()
        return
    
    # 2. Seleção de Dificuldade
    difficulty = renderer.draw_difficulty_selection()
    if not difficulty:
        tracker.release()
        pygame.quit()
        return
    
    game.set_difficulty(difficulty)
    
    clock = pygame.time.Clock()
    running = True
    show_pip = True

    try:
        while running:
            # Gerenciamento de eventos do sistema
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q: # Q para encerrar
                        running = False
                    if event.key == pygame.K_n: # N para novo jogo (reset total)
                        game.reset_game(full_reset=True)
                    if event.key == pygame.K_p: # P para mostrar/esconder PiP
                        show_pip = not show_pip

            # 1. Entrada: Captura e processamento de Visão Computacional
            frame_bgr, frame_rgb, landmarks = tracker.get_tracking_data()
            wrist_pos = None
            if landmarks:
                # Converte as coordenadas normalizadas (0-1) para pixels da tela
                wrist_pos = (int(landmarks['wrist'].x * config.WIDTH), 
                             int(landmarks['wrist'].y * config.HEIGHT))

            # 2. Processamento: Atualização da lógica física e regras do jogo
            result = game.update(wrist_pos)

            # 3. Saída: Desenho dos elementos na tela
            renderer.render_game(game, frame_rgb, show_pip)

            # 4. Tratamento de Eventos Especiais (Pontuação, Fim de Jogo ou Sons)
            if result:
                if result["event"] in ["POINT", "GAME_OVER"]:
                    # Toca som de ponto ou vitória
                    renderer.play_sound(result.get("type", result["event"]))
                    
                    # Se o jogador vencer ou marcar gol, solta fogos e desenha a mensagem junto
                    is_win = (result.get("type") == "WIN_PLAYER")
                    
                    if is_win or result.get("type") == "PLAYER_POINT":
                        renderer.draw_fireworks(
                            game.player_score, 
                            game.ai_score, 
                            game.level,
                            message=result["message"],
                            color=result["color"],
                            play_win_sound=is_win
                        )
                    else:
                        renderer.show_message(result["message"], game.player_score, game.ai_score, result["color"], game.level)
                    
                    if result["event"] == "GAME_OVER":
                        if game.winner == "PLAYER":
                            # Se venceu, avança para o próximo nível
                            game.next_level()
                        else:
                            # Se perdeu, reseta o jogo
                            game.reset_game(full_reset=True)
                elif result["event"] in ["HIT_PLAYER", "HIT_AI"]:
                    renderer.play_sound(result["event"])

            # Mantém a taxa de quadros estável em 60 FPS
            clock.tick(60)
    except Exception as e:
        print(f"{messages.UNEXPECTED_ERROR}: {e}")
    finally:
        # Encerra os recursos garantidamente
        tracker.release()
        pygame.quit()

if __name__ == "__main__":
    main()