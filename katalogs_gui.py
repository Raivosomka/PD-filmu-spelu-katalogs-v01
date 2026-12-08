# ==============================================================================
# TKINTER ŠPIKERIS — INTERAKTĪVS PARAUGS (bez klasēm / class)
# ==============================================================================
# Palaid šo failu VS Code, lai redzētu, kā katrs elements darbojas dzīvē!
# Vari droši skatīties kodu un izmantot atsevišķus fragmentus savā katalogs_gui.py.
# ==============================================================================

import tkinter as tk
from tkinter import messagebox, ttk  # messagebox -> paziņojumi, ttk -> modernāki elementi

# --- 1. SĀKOTNĒJIE TESTA DATI ---
piemera_dati = [
    {"nosaukums": "Interstellar", "tips": "Filma", "statuss": "Pabeigts", "vertejums": 10},
    {"nosaukums": "Hollow Knight", "tips": "Spēle", "statuss": "Plānots", "vertejums": 9},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "statuss": "Plānots", "vertejums": 8},
]


# --- 2. FUNKCIJAS (vienmēr definējam pirms pogu izveides!) ---

def atjaunot_sarakstu():
    """Notīra Listbox un ielādē aktuālos datus (ņemot vērā Checkbutton filtru)."""
    saraksta_logs.delete(0, tk.END)  # Izdzēš visu no 0. rindas līdz beigām
    tikai_planoti = filtra_var.get()  # Nolasa Checkbutton vērtību (True vai False)

    for nr, ieraksts in enumerate(piemera_dati, start=1):
        if tikai_planoti and ieraksts["statuss"] != "Plānots":
            continue  # Izlaižam, ja ieslēgts filtrs un statuss nav "Plānots"

        rinda = f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) — [{ieraksts['statuss']}] | {ieraksts['vertejums']}/10"
        saraksta_logs.insert(tk.END, rinda)


def pievienot_ierakstu():
    """Parāda, kā nolasīt Entry, OptionMenu, Combobox un pārbaudīt ievadi."""
    nosaukums = ievade_nosaukums.get().strip()# .strip() noņem liekās atstarpes
    tips = tips_var.get()                       # Nolasa OptionMenu (StringVar)
    statuss = statuss_combobox.get()            # Nolasa ttk.Combobox
    vertejums_teksts = ievade_vertejums.get().strip()

    # Validācija ar messagebox.showerror
    if nosaukums == "":
        messagebox.showerror("Kļūda", "Nosaukums nedrīkst būt tukšs!")
        return  # Pārtrauc funkciju, lai nepievienotu tukšu ierakstu

    # Vērtējuma validācija (tikai veseli skaitļi no 0 līdz 10)
    try:
        vertejums = int(vertejums_teksts)
        if vertejums < 0 or vertejums > 10:
            messagebox.showerror("Kļūda", "Vērtējumam jābūt no 0 līdz 10!")
            return
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumā drīkst ievadīt tikai skaitļus no 0 līdz 10!")
        return

    piemera_dati.append({
        "nosaukums": nosaukums,
        "tips": tips,
        "statuss": statuss,
        "vertejums": vertejums
    })

    # Notīra ievades lauku un atiestata izvēlnes
    ievade_nosaukums.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    tips_var.set("Filma")
    statuss_combobox.set("Plānots")

    atjaunot_sarakstu()
    messagebox.showinfo("Veiksmīgi", f"Pievienots: {nosaukums}")


def dzest_izveleto():
    """Parāda, kā atrast iezīmēto rindu Listbox un pajautāt apstiprinājumu."""
    iezimetais = saraksta_logs.curselection()  # Atgriež piem. (0,) vai () ja nekas nav izvēlēts

    if not iezimetais:
        messagebox.showwarning("Uzmanību", "Vispirms noklikšķini uz kāda ieraksta sarakstā!")
        return

    # Ja ieslēgts filtrs, indekss sarakstā var nesakrist ar piemera_dati indeksu
    if filtra_var.get():
        messagebox.showinfo("Padoms", "Lai dzēstu, vispirms izslēdz filtru 'Rādīt tikai plānotos'.")
        return

    indekss = iezimetais[0]
    nosaukums = piemera_dati[indekss]["nosaukums"]

    # Jā / Nē apstiprinājuma logs (atgriež True vai False)
    if messagebox.askyesno("Apstiprinājums", f"Vai tiešām vēlies izdzēst '{nosaukums}'?"):
        piemera_dati.pop(indekss)
        atjaunot_sarakstu()


def paradit_zinojumu(teksts):
    """Piemērs funkcijai ar parametru — šādu funkciju pogai piesaista ar lambda."""
    messagebox.showinfo("Lambda piemērs", teksts)


# --- 3. GALVENĀ LOGA IESTATĪJUMI ---
logs = tk.Tk()
logs.title("Tkinter špikeris (interaktīvs paraugs)")
logs.geometry("560x530")
logs.configure(bg="#f0f4f8")      # Fona krāsa HEX formātā
logs.resizable(False, False)      # Neļauj mainīt loga izmēru


# --- 4. VIRSRAKSTS (Label + pack) ---
virsraksts = tk.Label(
    logs,
    text="Tkinter elementu špikeris",
    font=("Arial", 15, "bold"),
    bg="#2b579a",
    fg="white",
    pady=10
)
virsraksts.pack(fill=tk.X)  # fill=tk.X izstiepj pa visu loga platumu


# --- 5. IEVADES FORMA (Frame + .grid()) ---
# SVARĪGI: Pašu Frame logā liekam ar .pack(), bet iekšā Frame izmantojam .grid()!
# Vienā un tajā pašā rāmī nekad nedrīkst jaukt .pack() un .grid().
formas_ramis = tk.Frame(logs, bg="#f0f4f8")
formas_ramis.pack(pady=12)

# 0. rinda: Entry (teksta ievade)
tk.Label(formas_ramis, text="Nosaukums (Entry):", bg="#f0f4f8", font=("Arial", 10, "bold")).grid(
    row=0, column=0, sticky="w", padx=8, pady=4
)
# SVARĪGI: Entry izveide un .grid() vienmēr 2 atsevišķās rindās!
ievade_nosaukums = tk.Entry(formas_ramis, width=28, font=("Arial", 10))
ievade_nosaukums.grid(row=0, column=1, sticky="w", padx=8, pady=4)

# 1. rinda: OptionMenu (izkrītošā izvēlne ar StringVar)
tk.Label(formas_ramis, text="Tips (OptionMenu):", bg="#f0f4f8", font=("Arial", 10, "bold")).grid(
    row=1, column=0, sticky="w", padx=8, pady=4
)
tips_var = tk.StringVar(value="Filma")  # Noklusējuma vērtība
tips_izvelne = tk.OptionMenu(formas_ramis, tips_var, "Filma", "Spēle")
tips_izvelne.config(width=12)
tips_izvelne.grid(row=1, column=1, sticky="w", padx=8, pady=4)

# 2. rinda: ttk.Combobox (modernāka izkrītošā izvēlne)
tk.Label(formas_ramis, text="Statuss (Combobox):", bg="#f0f4f8", font=("Arial", 10, "bold")).grid(
    row=2, column=0, sticky="w", padx=8, pady=4
)
statuss_combobox = ttk.Combobox(
    formas_ramis,
    values=["Plānots", "Pabeigts"],
    state="readonly",  # Neļauj lietotājam ierakstīt brīvu tekstu
    width=25
)
statuss_combobox.set("Plānots")
statuss_combobox.grid(row=2, column=1, sticky="w", padx=8, pady=4)

# 3. rinda: Vērtējums (0-10)
tk.Label(formas_ramis, text="Vērtējums (0-10):", bg="#f0f4f8", font=("Arial", 10, "bold")).grid(
    row=3, column=0, sticky="w", padx=8, pady=4
)
ievade_vertejums = tk.Entry(formas_ramis, width=10, font=("Arial", 10))
ievade_vertejums.grid(row=3, column=1, sticky="w", padx=8, pady=4)


# --- 6. ĶEKSĪTIS (Checkbutton) ---
filtra_var = tk.BooleanVar(value=False)
filtra_keksis = tk.Checkbutton(
    logs,
    text="Rādīt tikai 'Plānots' (Checkbutton piemērs)",
    variable=filtra_var,
    bg="#f0f4f8",
    font=("Arial", 10),
    command=atjaunot_sarakstu  # Bez iekavām! Izsaucas katru reizi, kad ieķeksē
)
filtra_keksis.pack(pady=4)


# --- 7. SARAKSTS (Listbox) ---
saraksta_logs = tk.Listbox(
    logs,
    width=62,
    height=9,
    font=("Courier New", 10),
    selectbackground="#2b579a"
)
saraksta_logs.pack(pady=6)


# --- 8. POGU RINDA (Frame + .grid() blakus viena otrai) ---
pogu_ramis = tk.Frame(logs, bg="#f0f4f8")
pogu_ramis.pack(pady=10)

# Poga BEZ argumentiem -> command=funkcijas_nosaukums (BEZ iekavām!)
tk.Button(
    pogu_ramis,
    text="Pievienot",
    bg="#2e7d32",
    fg="white",
    font=("Arial", 10, "bold"),
    width=12,
    command=pievienot_ierakstu
).grid(row=0, column=0, padx=6)

tk.Button(
    pogu_ramis,
    text="Dzēst izvēlēto",
    bg="#c62828",
    fg="white",
    font=("Arial", 10, "bold"),
    width=14,
    command=dzest_izveleto
).grid(row=0, column=1, padx=6)

# Poga AR argumentu -> izmanto lambda!
tk.Button(
    pogu_ramis,
    text="Lambda poga",
    bg="#1565c0",
    fg="white",
    font=("Arial", 10, "bold"),
    width=13,
    command=lambda: paradit_zinojumu("Šis teksts tika nodots funkcijai ar lambda!")
).grid(row=0, column=2, padx=6)


# --- 9. SĀKUMA IELĀDE UN LOGA PALAIŠANA ---
atjaunot_sarakstu()
logs.mainloop()  # Vienmēr pati pēdējā koda rinda!
