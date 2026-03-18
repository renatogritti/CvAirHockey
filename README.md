# Air Hockey Vision (v2.0)

![Air Hockey Vision](https://img.shields.io/badge/Version-2.0-blue.svg)
![Python](https://img.shields.io/badge/Python-3.13%2B-blue.svg)
![Pygame](https://img.shields.io/badge/Pygame-2.6.1-green.svg)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Latest-orange.svg)

Um simulador de AirHockey moderno e profissional inspirado em tênis, controlado inteiramente por visão computacional (webcam). Esta versão 2.0 traz uma experiência completa de torneio, níveis de dificuldade e suporte para tradução.

## 🚀 Novidades da Versão 2.0

- **Seleção de Dificuldade**: Escolha entre **Iniciante**, **Intermediário** ou **Avançado**. Cada nível ajusta a velocidade, o limite de aprendizado e a agressividade da IA.
- **Progressão por Fases**: Ao vencer um oponente, o jogo avança automaticamente para a próxima fase. A IA fica progressivamente mais rápida e habilidosa.
- **Visualização de Landmarks**: Agora é possível ver o esqueleto de rastreamento (ombro, cotovelo, pulso) diretamente no feed da câmera para feedback imediato sobre a precisão.
- **Internacionalização (i18n)**: Todo o sistema de mensagens foi movido para um módulo central (`messages.py`), permitindo tradução instantânea para qualquer idioma.
- **Novos Controles de Atalho**:
    - `N`: Inicia um Novo Jogo (reseta placar e fase).
    - `Q`: Sai do jogo a qualquer momento.
- **Melhorias Físicas**: Correção de bugs de colisão lateral e "clamping" nas bordas para evitar que a bola saia do campo.

## 🛠️ Requisitos

- Python 3.13 ou superior.
- Webcam funcional.
- Bibliotecas: `pygame`, `opencv-python`, `mediapipe`.

## 📦 Instalação

1. Clone o repositório ou baixe os arquivos.
2. Crie um ambiente virtual:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/Mac
   ```
3. Instale as dependências:
   ```bash
   pip install pygame opencv-python mediapipe
   ```
4. Certifique-se de que o arquivo `pose_landmarker.task` está na pasta raiz do projeto.

## 🎮 Como Jogar

Execute o arquivo principal:
```bash
python main.py
```

1. **Menu**: Escolha sua dificuldade (Teclas 1, 2 ou 3).
2. **Posição**: Fique em frente à câmera. O sistema detectará seu braço dominante automaticamente.
3. **Controle**: Mova seu pulso para cima e para baixo para mover a raquete.
4. **Objetivo**: Marque 5 pontos para vencer a partida e avançar de fase!

## 📂 Estrutura do Projeto

- `main.py`: Orquestrador principal e loop do jogo.
- `game_logic.py`: Física da bola, IA adaptativa e regras.
- `renderer.py`: Interface gráfica, animações de vitória (fogos) e HUD.
- `vision.py`: Integração com MediaPipe para rastreamento de pose.
- `messages.py`: Centralização de todos os textos do jogo.
- `config.py`: Parâmetros físicos e definições de dificuldade.

## 👤 Autor

- **Renato Gritti** - *Desenvolvedor Principal*

---
© 2026 AirHockey Vision Project
