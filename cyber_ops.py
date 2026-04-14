import subprocess
import os
import cv2 
import pyperclip 

def wifi_radar():
    """Scans the local airspace for connected devices using ARP"""
    try:
        result = subprocess.run(["arp", "-a"], capture_output=True, text=True)
        output = result.stdout
        device_count = output.count("at")
        
        if device_count > 0:
            report = f"Radar scan complete. I have detected {device_count} active devices connected to your local airspace."
            return report, output
        else:
            return "Radar scan complete. No other devices detected on this network segment.", output
    except Exception as e:
        return "Radar scan failed due to technical interference.", str(e)

def ghost_protocol():
    """Wipes digital footprints, temporary files, and terminal history"""
    try:
        if os.path.exists("temp_mic.wav"): os.remove("temp_mic.wav")
        if os.path.exists("temp_voice.wav"): os.remove("temp_voice.wav")
        if os.path.exists("aiva_eyes_debug.png"): os.remove("aiva_eyes_debug.png")
        if os.path.exists("Aiva_Audit_scanme_nmap_org.pdf"): os.remove("Aiva_Audit_scanme_nmap_org.pdf")
        if os.path.exists("hijacked_data.txt"): os.remove("hijacked_data.txt")
        if os.path.exists("intruder_alert.jpg"): os.remove("intruder_alert.jpg")
        
        os.system("cat /dev/null > ~/.bash_history")
        os.system("history -c")
        return True
    except:
        return False

def matrix_override():
    """Opens a new terminal with the Hollywood Matrix green falling code"""
    try:
        subprocess.Popen(["x-terminal-emulator", "-e", "cmatrix", "-b"])
        return True
    except Exception as e:
        return False

def capture_intruder():
    """Silently turns on the webcam, takes a photo, and saves it"""
    try:
        cap = cv2.VideoCapture(0)
        ret, frame = cap.read()
        if ret:
            cv2.imwrite("intruder_alert.jpg", frame)
            cap.release()
            return True
        cap.release()
        return False
    except Exception as e:
        return False

def extract_clipboard():
    """Reads the current clipboard (copied text) and saves it to a file"""
    try:
        data = pyperclip.paste()
        if data and data.strip():
            with open("hijacked_data.txt", "w") as f:
                f.write(data)
            return True, data[:100] 
        return False, "Clipboard is empty."
    except Exception as e:
        return False, str(e)