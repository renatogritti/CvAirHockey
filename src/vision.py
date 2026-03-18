"""
--------------------------------------------------------------------------------
Jogo: Air Hockey Vision
Arquivo: vision.py
Autor: Renato Gritti
Data: 2026-03-12
Descrição: Módulo de visão computacional para o Air Hockey Vision.
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
"""

import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import os
import config

class VisionTracker:
    """
    Classe responsável por capturar o vídeo da câmera e rastrear a posição do braço.
    Utiliza o MediaPipe para detectar marcos (landmarks) do corpo humano.
    """
    def __init__(self):
        """
        Inicializa o detector de pose do MediaPipe e a captura de vídeo.
        """
        # Configuração do MediaPipe Tasks (Modern API para Python 3.13+)
        model_path = os.path.join(os.path.dirname(__file__), '..', 'pose_landmarker.task')
        base_options = python.BaseOptions(model_asset_path=model_path)
        options = vision.PoseLandmarkerOptions(
            base_options=base_options,
            running_mode=vision.RunningMode.IMAGE)
        self.detector = vision.PoseLandmarker.create_from_options(options)
        self.cap = cv2.VideoCapture(0)

    def release(self):
        """
        Libera os recursos da câmera e do detector MediaPipe.
        """
        if self.cap.isOpened():
            self.cap.release()
        self.detector.close()

    def get_tracking_data(self):
        """
        Captura um frame da câmera e extrai os pontos de interesse do braço dominante.
        :return: Uma tupla contendo o frame BGR, o frame RGB e um dicionário de marcos.
        """
        ret, frame = self.cap.read()
        if not ret: return None, None, None
        
        # Espelhamento para ficar intuitivo (efeito de espelho)
        frame = cv2.flip(frame, 1) 
        rgb_frame_detect = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Converte para formato MediaPipe Image
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame_detect)
        
        # Processa o frame para detecção de pose
        results = self.detector.detect(mp_image)

        landmarks = {}
        if results.pose_landmarks:
            # Seleciona o conjunto de marcos baseado na configuração do braço dominante
            p_landmarks = results.pose_landmarks[0]
            
            if config.DOMINANT_ARM == 'RIGHT':
                mapping = config.LEFT_ARM_LANDMARKS
            else:
                mapping = config.RIGHT_ARM_LANDMARKS
            
            # Mapeia os índices do MediaPipe para nomes amigáveis (shoulder, elbow, wrist)
            landmarks = {
                name: p_landmarks[idx] for name, idx in mapping.items()
            }

            # Desenha o esqueleto no frame (BGR) para visualização
            h, w, _ = frame.shape
            pts = {}
            for name, landmark in landmarks.items():
                px, py = int(landmark.x * w), int(landmark.y * h)
                pts[name] = (px, py)
                cv2.circle(frame, (px, py), 5, (255, 255, 0), -1) # Ciano
            
            # Desenha as conexões (Braço)
            if 'shoulder' in pts and 'elbow' in pts:
                cv2.line(frame, pts['shoulder'], pts['elbow'], (255, 255, 0), 2)
            if 'elbow' in pts and 'wrist' in pts:
                cv2.line(frame, pts['elbow'], pts['wrist'], (255, 255, 0), 2)

        # Atualiza o rgb_frame final APÓS o desenho para que apareça no feed minificado
        rgb_frame_final = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        return frame, rgb_frame_final, landmarks