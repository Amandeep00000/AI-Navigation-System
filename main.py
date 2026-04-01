import threading
import time
from voice.speech_to_text import listen
from voice.text_to_speech import speak
from utils.command_router import process_command
from vision.object_detection import start_camera as start_object_camera
from gui.dashboard import start_dashboard
from config import shared


print("Navigation AI Starting...")

def voice_loop():
    print("Voice loop started")
    while True:
        
        listen()
        time.sleep(0.1)

def brain_loop():
    print("Brain loop started")
    while True:
        if shared.get("updated",False):
            process_command(shared.get("command",""))
            shared["updated"]=False
        time.sleep(0.1)


def camera_loop():
    while True:
        if shared.get("detect_on", False):
             print("Starting camera from main...")  
             # Resetting detect_on inside start_object_camera loop or here after it finishes
             start_object_camera()
             # Logic is already inside vision/object_detection.py to monitor detect_on
        time.sleep(0.5)

def speak_loop():
    while True:
         # Check if single speech string exists (for compatibility)
         current_speak = shared.get("speak")
         if current_speak:
            shared["speak"] = ""
            speak(current_speak)
            
         # Process the new prioritized speech queue
         if shared["speech_queue"]:
             msg = shared["speech_queue"].pop(0)
             speak(msg)
             
         time.sleep(0.1)

    
threading.Thread(target=voice_loop, daemon=True).start()
threading.Thread(target=brain_loop, daemon=True).start()
threading.Thread(target=speak_loop, daemon=True).start()
threading.Thread(target=start_dashboard, daemon=True).start()
threading.Thread(target=camera_loop, daemon=True).start()

while True:
    time.sleep(1)