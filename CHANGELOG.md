# Changelog - AirHockey Vision

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo.

## [2.0.0] - 2026-03-12

### Adicionado
- **Níveis de Dificuldade**: Implementado menu inicial para seleção de dificuldade (Iniciante, Intermediário, Avançado).
- **Progressão de Fase**: Sistema que aumenta o nível da IA automaticamente após a vitória do jogador.
- **Visualização de Pose**: Desenho do esqueleto de rastreamento (marcos do corpo) no feed da câmera.
- **Módulo de Mensagens**: Centralização de textos em `messages.py` para fácil tradução.
- **Controles**: Teclas de atalho `N` (Novo Jogo) e `Q` (Sair).
- **Animações**: Refinamento da animação de fogos de artifício com exibição de placar e nível.

### Corrigido
- **Bug de Colisão**: Bola não escapa mais pelas bordas superior e inferior (implementado clamping).
- **Regra de Toque**: Jogador não pode mais tocar na bola consecutivamente sem que ela toque em um oponente ou parede lateral.
- **Gerenciamento de Recursos**: Garantia de liberação da webcam ao fechar o jogo.
- **Erro de Variável**: Corrigido erro `name 'new_particles' is not defined` na animação de vitória.

### Alterado
- **Renderização**: Otimização da conversão de cores entre OpenCV e Pygame.
- **Configurações**: Parâmetros de IA agora são dinâmicos baseados na dificuldade.

## [1.0.0] - 2026-03-09
- Lançamento inicial com controle funcional por câmera e IA adaptativa básica.
