# -*- coding: utf-8 -*-

from random import randint
import tkinter as tk

# --- Initialisation des variables ---
humanPoint = 0
computerPoint = 0
nbParties = 0
nbEgalites = 0
player_name = ""

def raiseScore(computer, human):
    global humanPoint, computerPoint, nbParties, nbEgalites
    nbParties += 1
    
    if computer == human:
        nbEgalites += 1
        return

    rules = {
        1: [3, 4],
        2: [1, 4],
        3: [2],
        4: [1, 3]
    }

    if computer in rules[human]:
        humanPoint += 1
    else:
        computerPoint += 1


def play(human_choice):
    global computerPoint, humanPoint

    if player_name == "":
        resultat.config(text="Entrez un pseudo d'abord", fg="red")
        return

    computer = randint(1, 4)

    images = {
        1: rock,
        2: paper,
        3: scissors,
        4: well
    }

    lab1.configure(image=images[human_choice])
    lab3.configure(image=images[computer])

    old_human = humanPoint
    old_computer = computerPoint

    raiseScore(computer, human_choice)

    if humanPoint > old_human:
        resultat.config(text="Victoire", fg="green")
    elif computerPoint > old_computer:
        resultat.config(text="Défaite", fg="red")
    else:
        resultat.config(text="Égalité", fg="black")

    if nbParties > 0:
        taux = int((humanPoint / nbParties) * 100)
    else:
        taux = 0

    humanScore.configure(text=str(humanPoint))
    computerScore.configure(text=str(computerPoint))
    score3.configure(text=f"Égalités: {nbEgalites}\nParties: {nbParties}\nTaux de victoire: {taux}%")


def set_name(event=None):
    global player_name
    name = entry_name.get().strip()

    if name == "":
        resultat.config(text="Nom invalide", fg="red")
        return

    player_name = name
    texte1.config(text=player_name + " :")

    # Cache le bloc nom
    label_name.grid_forget()
    entry_name.grid_forget()
    btn_name.grid_forget()


def reset():
    global humanPoint, computerPoint, nbParties, nbEgalites, player_name

    humanPoint = 0
    computerPoint = 0
    nbParties = 0
    nbEgalites = 0
    player_name = ""

    humanScore.config(text="0")
    computerScore.config(text="0")
    score3.config(text="Stats")
    resultat.config(text="", fg="black")

    lab1.config(image=nothing)
    lab3.config(image=nothing)

    texte1.config(text="Humain :")

    # Réaffiche le bloc nom
    label_name.grid(row=0, column=0)
    entry_name.grid(row=0, column=1)
    btn_name.grid(row=0, column=2)


# --- Fonctions boutons ---
def play_rock(): play(1)
def play_paper(): play(2)
def play_scissors(): play(3)
def play_well(): play(4)


# --- Interface graphique ---
fenetre = tk.Tk()
fenetre.title("Roshambo Pro Edition")
fenetre.configure(bg="white")


# Images
nothing = tk.PhotoImage(file='nothing.gif')
versus = tk.PhotoImage(file='versus.gif')
rock = tk.PhotoImage(file='rock.gif')
paper = tk.PhotoImage(file='paper.gif')
scissors = tk.PhotoImage(file='scissors.gif')
well = tk.PhotoImage(file='well.gif')


# --- Bloc nom ---
label_name = tk.Label(fenetre, text="Nom :", bg="white", fg="black")
label_name.grid(row=0, column=0)

entry_name = tk.Entry(fenetre, bg="white", fg="black")
entry_name.grid(row=0, column=1)

btn_name = tk.Button(fenetre, text="Valider", command=set_name)
btn_name.grid(row=0, column=2)

fenetre.bind("<Return>", set_name)


# Titres
texte1 = tk.Label(fenetre, text="Humain :", font=("Helvetica", 12), bg="white", fg="black")
texte1.grid(row=1, column=0)

texte2 = tk.Label(fenetre, text="Machine :", font=("Helvetica", 12), bg="white", fg="black")
texte2.grid(row=1, column=2)


# Scores
humanScore = tk.Label(fenetre, text="0", font=("Helvetica", 20, "bold"), bg="white", fg="black")
humanScore.grid(row=2, column=0)

score3 = tk.Label(fenetre, text="Stats", font=("Helvetica", 10), bg="white", fg="black")
score3.grid(row=2, column=1)

computerScore = tk.Label(fenetre, text="0", font=("Helvetica", 20, "bold"), bg="white", fg="black")
computerScore.grid(row=2, column=2)


# Résultat
resultat = tk.Label(fenetre, text="", font=("Helvetica", 12), bg="white", fg="black")
resultat.grid(row=6, column=1)


# Images jeu
lab1 = tk.Label(fenetre, image=nothing, bg="white")
lab1.grid(row=3, column=0)

lab2 = tk.Label(fenetre, image=versus, bg="white")
lab2.grid(row=3, column=1)

lab3 = tk.Label(fenetre, image=nothing, bg="white")
lab3.grid(row=3, column=2)


# Boutons
btn_rock = tk.Button(fenetre, image=rock, command=play_rock)
btn_rock.grid(row=4, column=0)

btn_paper = tk.Button(fenetre, image=paper, command=play_paper)
btn_paper.grid(row=4, column=1)

btn_scissors = tk.Button(fenetre, image=scissors, command=play_scissors)
btn_scissors.grid(row=4, column=2)

btn_well = tk.Button(fenetre, image=well, command=play_well)
btn_well.grid(row=5, column=1)


# Reset
btn_reset = tk.Button(fenetre, text="Reset", command=reset)
btn_reset.grid(row=6, column=0)


fenetre.mainloop()