import cv2
import numpy as np
import time
import os
import sys
import pygame
import threading

# === 設定 ===
VIDEO_PATH = "BatApple.mp4"
BGM_PATH = "BatApple.mp3"
PIXEL_WIDTH = 80
THRESHOLD = 128
CHAR_ON = "1"
CHAR_OFF = "0"  # "□"や"0"でもOK
# =============

# 音楽再生（1回だけ）
def play_bgm():
    pygame.mixer.init()
    pygame.mixer.music.load(BGM_PATH)
    pygame.mixer.music.play()  # ループなし

# 音楽スレッド開始
threading.Thread(target=play_bgm, daemon=True).start()

# 動画を開く
cap = cv2.VideoCapture(VIDEO_PATH)
if not cap.isOpened():
    print("動画が開けません")
    sys.exit()

fps = cap.get(cv2.CAP_PROP_FPS)
ret, frame = cap.read()
if not ret:
    print("最初のフレームが読めません")
    sys.exit()

height, width, _ = frame.shape
aspect_ratio = height / width
PIXEL_HEIGHT = int(PIXEL_WIDTH * aspect_ratio * 0.5)  # 縦横比補正（文字は縦長なので）

# 画面クリア関数（WindowsとUnix対応）
def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

# フレーム時間
frame_time = 1.0 / fps if fps > 0 else 1 / 30

cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

try:
    while cap.isOpened():
        start_time = time.time()

        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        small = cv2.resize(gray, (PIXEL_WIDTH, PIXEL_HEIGHT), interpolation=cv2.INTER_NEAREST)
        binary = (small < THRESHOLD).astype(np.uint8)

        # フレームを文字列に変換
        output = ""
        for row in binary:
            line = ''.join(CHAR_ON if pixel else CHAR_OFF for pixel in row)
            output += line + "\n"

        clear_console()
        print(output, end='')

        # 遅延処理
        elapsed = time.time() - start_time
        time.sleep(max(0, frame_time - elapsed-0.002))

except KeyboardInterrupt:
    print("\n停止しました。")

finally:
    cap.release()
    pygame.mixer.music.stop()
