import os
import subprocess
import datetime
import webbrowser

# psutil (RAM/CPU sathi) import karnya cha try kara
try:
    import psutil
except ImportError:
    psutil = None

def execute_command(text):
    text = text.lower()

    # ==========================================
    # 1. TIME, DATE & SYSTEM HACKER MODE
    # ==========================================
    if "time" in text:
        now = datetime.datetime.now()
        return f"The current time is {now.strftime('%I:%M %p')}."

    if "date" in text:
        today = datetime.datetime.now()
        return f"Today is {today.strftime('%B %d, %Y')}."

    if "ip address" in text or "my ip" in text:
        try:
            ip = subprocess.check_output("hostname -I", shell=True).decode('utf-8').strip().split()[0]
            return f"Your local network IP address is {ip}."
        except:
            return "I couldn't retrieve the IP address."

    if "system status" in text or "ram usage" in text:
        if psutil:
            ram = psutil.virtual_memory().percent
            cpu = psutil.cpu_percent(interval=1)
            return f"Your CPU usage is at {cpu} percent, and RAM usage is at {ram} percent."
        else:
            return "I cannot read system status. Please install the psutil library."

    if "battery" in text or "power status" in text:
        if psutil and psutil.sensors_battery():
            battery = psutil.sensors_battery()
            percent = battery.percent
            plugged = "charging" if battery.power_plugged else "on battery power"
            return f"Your system battery is at {percent} percent and is currently {plugged}."
        else:
            try:
                # Fallback directly reading from Kali Linux hardware
                battery = subprocess.check_output("cat /sys/class/power_supply/BAT0/capacity", shell=True).decode('utf-8').strip()
                return f"Your system battery is currently at {battery} percent."
            except:
                return "Battery information is not available."

    # ==========================================
    # 2. APP LAUNCHERS & WORKSPACE
    # ==========================================
    if "open terminal" in text or "start terminal" in text:
        subprocess.Popen(["x-terminal-emulator"])
        return "Opening a new secure terminal for you."

    if "open youtube" in text:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube."
    
    if "open google" in text:
        webbrowser.open("https://www.google.com")
        return "Opening Google."

    if "open browser" in text or "open firefox" in text:
        subprocess.Popen(["firefox"], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
        return "Opening Firefox browser."

    if "open vs code" in text or "open visual studio" in text:
        try:
            subprocess.Popen(["code"], shell=True) 
            return "Launching Visual Studio Code."
        except:
            return "Failed to launch VS Code."

    if "start development" in text or "open my project" in text:
        try:
            # Tumchya savings_app cha path set kela ahe
            project_path = "/home/cv/Documents/savings_app" 
            subprocess.Popen(["code", project_path], shell=True)
            return "Launching your development workspace. All systems go."
        except Exception as e:
            return f"Failed to launch the workspace. Error: {e}"

    # ==========================================
    # 3. WEB SEARCH & UTILITIES
    # ==========================================
    if text.startswith("search "):
        query = text.replace("search ", "").strip()
        if query:
            webbrowser.open(f"https://www.google.com/search?q={query}")
            return f"Searching the web for '{query}'."

    if text.startswith("note down ") or text.startswith("take a note "):
        note_content = text.replace("note down ", "").replace("take a note ", "").strip()
        if note_content:
            try:
                with open("Aiva_notes.txt", "a", encoding="utf-8") as f:
                    f.write(f"- {note_content}\n")
                return "Note saved successfully to your files."
            except Exception as e:
                return f"Failed to save note. Error: {e}"
        else:
            return "What exactly would you like me to note down?"

    if text.startswith("read "):
        filename = text.replace("read ", "").strip()
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            return f"READ_FILE:{filename}:::{content}"
        except FileNotFoundError:
            return f"Error: I could not find a file named '{filename}'."

    # ==========================================
    # 4. KALI LINUX SYSTEM CONTROLS
    # ==========================================
    if "clear terminal" in text or "clear screen" in text:
        os.system('clear')
        return "Terminal cleared."

    if "volume max" in text or "full volume" in text:
        os.system("pactl set-sink-volume @DEFAULT_SINK@ 100%")
        return "Volume set to maximum."
        
    if "mute volume" in text or "mute system" in text:
        os.system("pactl set-sink-volume @DEFAULT_SINK@ 0%")
        return "System muted."

    return None