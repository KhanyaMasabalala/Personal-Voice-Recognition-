import os
import subprocess
import datetime
import webbrowser
import urllib.parse

def speak(text):
    """Uses the built-in Windows SAPI voice via PowerShell.
    Requires absolutely no external Python libraries!"""
    print(f"Assistant: {text}")
    # Escape quotes for PowerShell safety
    safe_text = text.replace('"', "'")
    ps_command = f'Add-Type -AssemblyName System.Speech; $synth = New-Object System.Speech.Synthesis.SpeechSynthesizer; $synth.Speak("{safe_text}")'
    
    # Run quietly in the background
    subprocess.run(["powershell", "-Command", ps_command], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def show_commands():
    """Displays a list of available commands."""
    print("\n" + "="*40)
    print("       🎙️ VOICE ASSISTANT SYSTEM 🎙️")
    print("="*40)
    print("• Type 'time'      -> Get current time")
    print("• Type 'search X'  -> Search Google for X")
    print("• Type 'youtube'   -> Open YouTube")
    print("• Type 'exit'      -> Shut down system")
    print("="*40 + "\n")

def get_fallback_command():
    """Fallback text interface since Python 3.14 blocks local audio compilation."""
    try:
        command = input("\nType your command here (or press Enter to exit): ")
        return command.lower().strip()
    except (KeyboardInterrupt, EOFError):
        return "exit"

def execute_command(command):
    """Evaluates the command and maps it to the proper action rule."""
    if not command:
        return True

    # Action Rule 1: Tell Time
    if 'time' in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current_time}")

    # Action Rule 2: Web Search
    elif 'search' in command:
        search_query = command.split('search')[-1].strip()
        if search_query:
            url = f"https://www.google.com/search?q={urllib.parse.quote(search_query)}"
            webbrowser.open(url)
            speak(f"Searching Google for {search_query}")
        else:
            speak("What would you like me to search for?")

    # Action Rule 3: Open Desktop/Web Apps
    elif 'youtube' in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    # Action Rule 4: Safely Exit
    elif 'exit' in command or 'stop' in command:
        speak("Goodbye! Shutting down system.")
        return False
        
    else:
        speak("I am sorry, I do not recognize that command.")
        
    return True

# --- Application Entry Point ---
if __name__ == "__main__":
    speak("Initializing Voice Assistant text bridge.")
    show_commands()
    speak("System is ready. What can I do for you?")
    
    assistant_active = True
    while assistant_active:
        user_intent = get_fallback_command()
        if user_intent == "":
            break
        assistant_active = execute_command(user_intent)