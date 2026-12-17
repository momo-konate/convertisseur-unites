from tkinter import Tk, Label, Entry, Button
from tkinter.ttk import Combobox

# Valeur de chaque unité dans l'unité de base (m, kg, L)
UNITES = {
    "Longueur": {"Miles": 1609.344, "Km": 1000, "m": 1, "cm": 0.01,
                 "mm": 0.001, "Pieds": 0.3048, "Pouces": 0.0254},
    "Masse": {"Tonnes": 1000, "Kg": 1, "g": 0.001,
              "Livres": 0.45359237, "Onces": 0.028349523},
    "Volume": {"m³": 1000, "L": 1, "cl": 0.01, "ml": 0.001,
               "Gallons US": 3.785411784},
    "Température": {"°C": None, "°F": None, "K": None},
}


def convertir_temperature(valeur, de, vers):
    # 1) vers Celsius
    if de == "°F":
        valeur = (valeur - 32) * 5 / 9
    elif de == "K":
        valeur = valeur - 273.15
    # 2) de Celsius vers l'unité demandée
    if vers == "°F":
        return valeur * 9 / 5 + 32
    if vers == "K":
        return valeur + 273.15
    return valeur


def calculer():
    try:
        valeur = float(entree.get().replace(",", "."))
    except ValueError:
        resultat.config(text="Nombre invalide")
        return

    categorie = choix_categorie.get()
    de, vers = choix_de.get(), choix_vers.get()

    if categorie == "Température":
        total = convertir_temperature(valeur, de, vers)
    else:
        total = valeur * UNITES[categorie][de] / UNITES[categorie][vers]

    resultat.config(text=f"{total:.6g}")


def changer_categorie(event=None):
    unites = list(UNITES[choix_categorie.get()])
    choix_de.config(values=unites)
    choix_vers.config(values=unites)
    choix_de.set(unites[0])
    choix_vers.set(unites[1])
    resultat.config(text="0")


window = Tk()
window.title("Convertisseur d'unités")
window.config(padx=20, pady=20)

choix_categorie = Combobox(values=list(UNITES), state="readonly", width=14)
choix_categorie.set("Longueur")
choix_categorie.bind("<<ComboboxSelected>>", changer_categorie)
choix_categorie.grid(column=1, row=0, pady=5)

entree = Entry(width=15)
entree.grid(column=1, row=1, pady=5)
entree.focus()

choix_de = Combobox(state="readonly", width=11)
choix_de.grid(column=2, row=1, padx=5)

Label(text="est égal à").grid(column=0, row=2)
resultat = Label(text="0", width=15)
resultat.grid(column=1, row=2, pady=5)

choix_vers = Combobox(state="readonly", width=11)
choix_vers.grid(column=2, row=2, padx=5)

Button(text="Calculer", command=calculer).grid(column=1, row=3, pady=5)

changer_categorie()
window.mainloop()