import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
from gtts import gTTS
import os
import pyperclip

# Comprehensive language dictionary mapping display names to ISO codes
LANGUAGES = {
    'English': 'en',
    'Spanish': 'es',
    'French': 'fr',
    'German': 'de',
    'Chinese (Simplified)': 'zh-CN',
    'Arabic': 'ar',
    'Hindi': 'hi',
    'Japanese': 'ja',
    'Russian': 'ru',
    'Portuguese': 'pt',
    'Italian': 'it'
}

# ==========================================
#          CORE FUNCTIONALITY METHODS
# ==========================================

def translate_text():
    """Fetches text, calls deep-translator API, and outputs result."""
    try:
        # 1. Read dropdown selections
        src_lang_name = src_dropdown.get()
        tgt_lang_name = tgt_dropdown.get()
        
        src_code = LANGUAGES[src_lang_name]
        tgt_code = LANGUAGES[tgt_lang_name]
        
        # 2. Get input text from widget
        text_to_translate = input_text.get("1.0", tk.END).strip()
        
        if not text_to_translate:
            messagebox.showwarning("Input Error", "Please type or paste text into the input field.")
            return

        # 3. Call API and display results
        translated = GoogleTranslator(source=src_code, target=tgt_code).translate(text_to_translate)
        
        output_text.config(state="normal") # Open text box for writing
        output_text.delete("1.0", tk.END)    # Clear old results
        output_text.insert(tk.END, translated) # Insert new text
        output_text.config(state="disabled") # Lock text box to protect from manual edits
        
    except Exception as e:
        messagebox.showerror("API Error", f"Could not complete translation. Details: {str(e)}")

def clear_fields():
    """Resets all fields to defaults."""
    input_text.delete("1.0", tk.END)
    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.config(state="disabled")
    src_dropdown.set("English")
    tgt_dropdown.set("Spanish")

def copy_to_clipboard():
    """Copies output field contents to OS clipboard."""
    text_to_copy = output_text.get("1.0", tk.END).strip()
    if text_to_copy:
        pyperclip.copy(text_to_copy)
        messagebox.showinfo("Success", "Translation copied safely to clipboard!")
    else:
        messagebox.showwarning("Copy Error", "There is no text in the translation box to copy.")

def play_audio():
    """Generates Text-to-Speech audio file and triggers standard system playback."""
    text_to_speak = output_text.get("1.0", tk.END).strip()
    tgt_lang_name = tgt_dropdown.get()
    tgt_code = LANGUAGES[tgt_lang_name]
    
    if not text_to_speak:
        messagebox.showwarning("Audio Error", "Please translate some text first before clicking 'Listen'.")
        return
        
    try:
        # Create temporary audio object
        tts = gTTS(text=text_to_speak, lang=tgt_code, slow=False)
        filename = "temp_translation_speech.mp3"
        tts.save(filename)
        
        # Cross-platform execution call to default sound player
        if os.name == 'nt':  # Windows OS
            os.system(f"start {filename}")
        else:  # macOS / Linux distributions
            os.system(f"open {filename}" if os.uname().sysname == 'Darwin' else f"xdg-open {filename}")
            
    except Exception as e:
        messagebox.showerror("Audio Engine Error", f"Could not render speech: {str(e)}")


# ==========================================
#          TKINTER UI LAYOUT CONFIGURATION
# ==========================================

root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("620x560")
root.configure(bg="#f4f4f9")
root.resizable(False, False) # Freezes application aspect ratio for stability

# --- Row 1: Language Dropdowns Frame ---
frame_lang = tk.Frame(root, bg="#f4f4f9")
frame_lang.pack(pady=20)

tk.Label(frame_lang, text="Source Language:", font=("Arial", 10, "bold"), bg="#f4f4f9").grid(row=0, column=0, padx=5)
src_dropdown = ttk.Combobox(frame_lang, values=list(LANGUAGES.keys()), state="readonly", width=15)
src_dropdown.grid(row=0, column=1, padx=10)
src_dropdown.set("English")

tk.Label(frame_lang, text="➔  Target Language:", font=("Arial", 10, "bold"), bg="#f4f4f9").grid(row=0, column=2, padx=5)
tgt_dropdown = ttk.Combobox(frame_lang, values=list(LANGUAGES.keys()), state="readonly", width=15)
tgt_dropdown.grid(row=0, column=3, padx=10)
tgt_dropdown.set("Spanish")

# --- Row 2: Input Box ---
tk.Label(root, text="Enter Text to Translate:", font=("Arial", 10, "bold"), bg="#f4f4f9").pack(anchor="w", padx=45)
input_text = tk.Text(root, height=7, width=66, font=("Arial", 11), wrap="word", relief="solid", bd=1)
input_text.pack(pady=5)

# --- Row 3: Translate Main Trigger Button ---
btn_translate = tk.Button(root, text="Translate Now", font=("Arial", 11, "bold"), bg="#4CAF50", fg="white", bd=0, padx=20, pady=6, activebackground="#43a047", cursor="hand2", command=translate_text)
btn_translate.pack(pady=15)

# --- Row 4: Output Box ---
tk.Label(root, text="Translated Output:", font=("Arial", 10, "bold"), bg="#f4f4f9").pack(anchor="w", padx=45)
output_text = tk.Text(root, height=7, width=66, font=("Arial", 11), wrap="word", bg="#eef2f7", state="disabled", relief="solid", bd=1)
output_text.pack(pady=5)

# --- Row 5: Utility / Usability Action Frame ---
frame_actions = tk.Frame(root, bg="#f4f4f9")
frame_actions.pack(pady=20)

btn_copy = tk.Button(frame_actions, text="📋 Copy Text", font=("Arial", 10), bg="#2196F3", fg="white", bd=0, padx=12, pady=5, cursor="hand2", command=copy_to_clipboard)
btn_copy.grid(row=0, column=0, padx=10)

btn_speak = tk.Button(frame_actions, text="🔊 Listen", font=("Arial", 10), bg="#ff9800", fg="white", bd=0, padx=12, pady=5, cursor="hand2", command=play_audio)
btn_speak.grid(row=0, column=1, padx=10)

btn_clear = tk.Button(frame_actions, text="🔄 Clear All", font=("Arial", 10), bg="#f44336", fg="white", bd=0, padx=12, pady=5, cursor="hand2", command=clear_fields)
btn_clear.grid(row=0, column=2, padx=10)

# Keeps user window running loop active until exit
root.mainloop()