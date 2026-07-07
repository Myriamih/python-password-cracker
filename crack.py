import tkinter as tk
from tkinter import filedialog, messagebox
import hashlib
import threading

# Variable globale pour contrôler l'état du thread
stop_event = threading.Event()

def start_cracking():
    hash_to_crack = hash_entry.get().strip()
    if not hash_to_crack:
        messagebox.showerror("Error", "Veuillez entrer un hash.")
        return

    wordlist_path = filedialog.askopenfilename(title="Sélectionner une liste de mots")
    if not wordlist_path:
        return

    stop_event.clear() # Réinitialise l'état avant de commencer
    result_text.delete(1.0, tk.END)

    def crack():
        found = False
        try:
            with open(wordlist_path, "r", encoding='utf-8', errors='ignore') as file:
                for word in file:
                    if stop_event.is_set(): # Vérifie si on doit s'arrêter
                        result_text.insert(tk.END, "\n--- Attaque arrêtée par l'utilisateur ---\n")
                        return
                    
                    word = word.strip()
                    hashed = hashlib.sha256(word.encode()).hexdigest()
                    
                    # Mise à jour de l'UI (on limite l'affichage pour la performance)
                    if len(result_text.get("1.0", tk.END)) < 5000: 
                        result_text.insert(tk.END, f"Tentative: {word}\n")
                        result_text.see(tk.END)
                        
                    if hashed == hash_to_crack:
                        result_text.insert(tk.END, f"\n✅ Mot de passe trouvé : {word}\n")
                        found = True
                        break
            if not found:
                result_text.insert(tk.END, "\n❌ Mot de passe non trouvé.\n")
        except Exception as e:
            messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")

    threading.Thread(target=crack, daemon=True).start()

def stop_cracking():
    stop_event.set()

# --- Interface ---
root = tk.Tk()
root.title("Password Cracker Pro")
root.geometry("600x550")

tk.Label(root, text="SHA256 Hash :").pack(pady=5)
hash_entry = tk.Entry(root, width=70)
hash_entry.pack(pady=5)

frame_btn = tk.Frame(root)
frame_btn.pack(pady=10)

tk.Button(frame_btn, text="Démarrer", command=start_cracking, bg="green", fg="white").pack(side=tk.LEFT, padx=5)
tk.Button(frame_btn, text="Arrêter", command=stop_cracking, bg="red", fg="white").pack(side=tk.LEFT, padx=5)

result_text = tk.Text(root, height=20, width=80)
result_text.pack(pady=5)

root.mainloop()