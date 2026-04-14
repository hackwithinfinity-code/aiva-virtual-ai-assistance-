import customtkinter as ctk
import threading
import speech_recognition as sr
import subprocess
import sys
from ai_engine import get_ai_response
from commands import execute_command

# UI Theme Setup (Dark Mode & Blue Accent)
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class AivaGUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window Setup
        self.title("AIVA - Personal AI Assistant")
        self.geometry("500x650")
        self.resizable(False, False)
        
        # 1. Main Chat Display (Terminal Replacement)
        self.chat_box = ctk.CTkTextbox(self, width=460, height=450, font=("Consolas", 14), 
                                       fg_color="#1E1E1E", text_color="#00FF00")
        self.chat_box.pack(pady=20)
        self.chat_box.insert("0.0", "[System]: Booting up Aiva Visual Interface...\n\n")
        self.chat_box.configure(state="disabled") # Read-only
        
        # 2. Status Indicator
        self.status_label = ctk.CTkLabel(self, text="Status: Sleeping 💤", 
                                         font=("Helvetica", 18, "bold"), text_color="gray")
        self.status_label.pack(pady=10)
        
        # 3. Mic / Start Button
        self.mic_btn = ctk.CTkButton(self, text="🎙️ Wake Up Aiva", height=50, width=200, 
                                     font=("Helvetica", 16, "bold"), command=self.start_listening_thread)
        self.mic_btn.pack(pady=10)
        
        self.is_listening = False

    def log_message(self, sender, message, color="#FFFFFF"):
        """Displays text in the chat box"""
        self.chat_box.configure(state="normal")
        if sender == "Aiva":
            self.chat_box.insert("end", f"[Aiva]: {message}\n\n")
        elif sender == "You":
            self.chat_box.insert("end", f"[You]: {message}\n\n")
        else:
            self.chat_box.insert("end", f"{message}\n\n")
            
        self.chat_box.see("end") # Auto-scroll to bottom
        self.chat_box.configure(state="disabled")

    def speak(self, text):
        clean_text = text.replace("*", "").replace("#", "").replace('"', '').replace("'", "")
        try:
            subprocess.run([
                "edge-tts", "--voice", "en-US-ChristopherNeural",
                "--rate=+17%", "--text", clean_text, "--write-media", "temp.mp3"
            ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            subprocess.run(["mpg123", "-q", "temp.mp3"])
        except:
            pass

    def start_listening_thread(self):
        """Starts the AI brain in a separate thread so GUI doesn't freeze"""
        if not self.is_listening:
            self.is_listening = True
            self.mic_btn.configure(state="disabled", text="Working...")
            
            # Start background thread
            thread = threading.Thread(target=self.run_ai_engine)
            thread.daemon = True
            thread.start()

    def run_ai_engine(self):
        """The core logic that runs behind the UI"""
        recognizer = sr.Recognizer()
        recognizer.pause_threshold = 2.0
        
        self.status_label.configure(text="🎤 Listening... Speak now", text_color="#00BFFF")
        
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            try:
                audio = recognizer.listen(source, timeout=7, phrase_time_limit=30)
                
                self.status_label.configure(text="⏳ Processing Audio...", text_color="#FFA500")
                user_input = recognizer.recognize_google(audio)
                
                # ---> BAROBAR JAGEVAR ADD KELI LINE <---
                user_input = user_input.replace("I was", "Aiva").replace("Ava", "Aiva").replace("Eva", "Aiva").replace("I wa", "Aiva").replace("highway", "Aiva")
                
                self.log_message("You", user_input)
                
                # Check Commands or AI
                if user_input.lower() in ["exit", "quit", "shutdown", "close"]:
                    farewell = "Shutting down the interface. Goodbye."
                    self.status_label.configure(text="🔴 Shutting Down", text_color="red")
                    self.log_message("Aiva", farewell)
                    self.speak(farewell)
                    self.quit()
                    return

                cmd_output = execute_command(user_input)
                
                if cmd_output:
                    self.log_message("Aiva", cmd_output)
                    self.speak(cmd_output)
                else:
                    self.status_label.configure(text="🧠 Thinking...", text_color="#9370DB")
                    response = get_ai_response(user_input)
                    self.log_message("Aiva", response)
                    self.speak(response)

            except sr.WaitTimeoutError:
                self.log_message("System", "❌ Timeout: I didn't hear anything.")
            except sr.UnknownValueError:
                self.log_message("System", "❌ Error: Couldn't understand the audio.")
            except Exception as e:
                self.log_message("System", f"❌ Mic Error: {e}")

        # Reset UI after task is done
        self.status_label.configure(text="Status: Sleeping 💤", text_color="gray")
        self.mic_btn.configure(state="normal", text="🎙️ Wake Up Aiva")
        self.is_listening = False

if __name__ == "__main__":
    app = AivaGUI()
    
    # Boot sequence greeting
    greeting = "System visual interface is online. Ready for input."
    app.log_message("Aiva", greeting)
    threading.Thread(target=app.speak, args=(greeting,), daemon=True).start()
    
    app.mainloop()