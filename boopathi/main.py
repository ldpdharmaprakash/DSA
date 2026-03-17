import cv2
import threading
from fer import FER
import customtkinter as ctk
from PIL import Image, ImageTk
from youtubesearchpython import VideosSearch
import yt_dlp
import vlc
import time
import numpy as np
import logging

# --- App Setup ---
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

app = ctk.CTk()
app.title("Emotion-Based Music Player 3000")
app.geometry("1100x800")

emotion_var = ctk.StringVar(value="Detecting Emotion...")
song_var = ctk.StringVar(value="Initializing Music...")
last_emotion = ""
player = None
running = True

# --- Visual Elements ---
main_frame = ctk.CTkFrame(app, fg_color="#131729", corner_radius=25)
main_frame.place(relx=0.5, rely=0.5, anchor="center", width=1000, height=700)

video_frame = ctk.CTkFrame(main_frame, fg_color="#141c2f")
video_frame.pack(pady=20)
video_label = ctk.CTkLabel(video_frame, text="")
video_label.pack()

emotion_label = ctk.CTkLabel(main_frame, textvariable=emotion_var, font=("Arial", 32, "bold"), text_color="#00ffff")
emotion_label.pack(pady=(20,5))

song_title_label = ctk.CTkLabel(main_frame, textvariable=song_var, font=("Arial", 20, "bold"), text_color="#ff00ff")
song_title_label.pack()

visualizer_canvas = ctk.CTkCanvas(main_frame, width=700, height=120, bg="#0f0f1f", highlightthickness=0)
visualizer_canvas.pack(pady=10)

bars = []
for i in range(45):
    x = i * (12 + 4)
    bar = visualizer_canvas.create_rectangle(x, 120, x + 12, 120, fill="#00ffff", outline="")
    bars.append(bar)

# --- Emotion Detection Model ---
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

# Initialize the FER detector with a safe fallback. mtcnn can be slow or unavailable
# on some systems; try a non-mtcnn init first and fall back if needed.
try:
    detector = FER(mtcnn=False)
    logging.info("FER detector initialized without MTCNN.")
except Exception:
    logging.exception("FER(mtcnn=False) failed, trying with mtcnn=True...")
    try:
        detector = FER(mtcnn=True)
        logging.info("FER detector initialized with MTCNN.")
    except Exception:
        logging.exception("Failed to initialize FER detector. Emotion detection will be disabled.")
        detector = None

def animate_visualizer():
    if not running: return
    for bar in bars:
        height = np.random.randint(25, 110)
        visualizer_canvas.coords(bar, visualizer_canvas.coords(bar)[0], 120 - height,
                                 visualizer_canvas.coords(bar)[2], 120)
    visualizer_canvas.after(80, animate_visualizer)

def search_youtube_video(emotion: str):
    mapping = {
        "happy": "happy upbeat pop songs",
        "sad": "emotional slow music",
        "angry": "energetic rock",
        "neutral": "lofi chillhop mix",
        "surprise": "trending edm hits"
    }
    query = mapping.get(emotion.lower(), "relaxing ambient music")
    try:
        results = VideosSearch(query, limit=1).result()
        url = results['result'][0]['link']
        title = results['result'][0]['title']
        return url, title
    except Exception:
        logging.exception("YouTube search failed for query: %s", query)
        return None, "(No results)"

def play_youtube_audio(url):
    global player
    if player:
        player.stop()
    if not url:
        logging.warning("No URL provided to play_youtube_audio(). Skipping playback.")
        return
    try:
        ydl_opts = {'format': 'bestaudio/best', 'quiet': True}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            # yt_dlp returns a direct audio stream URL in 'url' for some extractors
            audio_url = info.get('url') or info.get('formats', [])[0].get('url')
        instance = vlc.Instance()
        player = instance.media_player_new()
        media = instance.media_new(audio_url)
        player.set_media(media)
        player.play()
        logging.info("Started playback for %s", url)
        animate_visualizer()
    except Exception:
        logging.exception("Failed to play audio for URL: %s", url)

def camera_loop():
    global last_emotion
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        logging.error("Camera (index 0) could not be opened. Check your webcam or index.")
        emotion_var.set("Camera not found")
        return
    while running:
        ret, frame = cap.read()
        if not ret:
            time.sleep(0.1)
            continue
        try:
            if detector is not None:
                results = detector.detect_emotions(frame)
                if results:
                    dominant = max(results[0]["emotions"], key=results[0]["emotions"].get)
                    emotion_var.set(f"Emotion: {dominant.capitalize()}")
                    if dominant != last_emotion:
                        last_emotion = dominant
                        url, title = search_youtube_video(dominant)
                        song_var.set(f"Now Playing: {title}")
                        if url:
                            play_youtube_audio(url)
                        else:
                            logging.warning("No URL returned for emotion %s", dominant)
            else:
                # Detector not available — indicate on UI and skip detection
                emotion_var.set("Emotion: (disabled)")
        except:
            emotion_var.set("Emotion: Unknown")

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(rgb)
        imgtk = ImageTk.PhotoImage(image=img)
        video_label.imgtk = imgtk
        video_label.configure(image=imgtk)
        # small sleep for UI responsiveness; detection is the slow part
        time.sleep(0.03)

threading.Thread(target=camera_loop, daemon=True).start()

def on_close():
    global running
    running = False
    if player:
        player.stop()
    app.destroy()

app.protocol("WM_DELETE_WINDOW", on_close)
app.mainloop()