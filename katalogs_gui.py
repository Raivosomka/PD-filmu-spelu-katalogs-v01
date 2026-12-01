# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for ieraksts in katalogs:
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10"
        saraksta_logs.insert(tk.END, teksts)

def pievienot_ierakstu():
    n = ievade_nosaukums.get()
    t = ievade_tips.get()
    z = ievade_zanrs.get()
    v = int(ievade_vertejums.get())
    s = ievade_statuss.get()

    katalogs.append({
        "nosaukums": n, 
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    ievade_nosaukums.delete(0, tk.END)
    ievade_tips.delete(0, tk.END)
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_statuss.delete(0, tk.END)
    atjaunot_sarakstu()

logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("500x800")

tk.Label(logs, text="Mans katalogs").grid(row=1, column=1)

saraksta_logs = tk.Listbox(logs, width=55, height=10)
saraksta_logs.grid(row=1, column=1)

tk.Label(logs, text="Nosaukums:").grid(row=2, column=0)
ievade_nosaukums = tk.Entry(logs)
ievade_nosaukums.grid(row=2, column=1)

tk.Label(logs, text="Tips (Filma/Spēle):").grid(row=3, column=0)
ievade_tips = tk.Entry(logs)
ievade_tips.grid(row=3, column=1)

tk.Label(logs, text="Žanrs:").grid(row=4, column=0)
ievade_zanrs = tk.Entry(logs)
ievade_zanrs.grid(row=4, column=1)

tk.Label(logs, text="Vērtējums (0-10):").grid(row=5, column=0)
ievade_vertejums = tk.Entry(logs)
ievade_vertejums.grid(row=5, column=1)

tk.Label(logs, text="Statuss (Pabeigts/Plānots):").grid(row=6, column=0)
ievade_statuss = tk.Entry(logs)
ievade_statuss.grid(row=6, column=1)

tk.Button(logs, text="Pievienot", command=pievienot_ierakstu).grid(row=7, column=0)

atjaunot_sarakstu()
logs.mainloop()
