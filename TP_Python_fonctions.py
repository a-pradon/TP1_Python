"""
PRADON Aymeric
18/09/2025
TP Python n°1
To do: tout
"""
import tkinter as tk

calendrier={"JANVIER":1, "FÉVRIER":2, "MARS":3, "AVRIL":4, "MAI":5, "JUIN":6, "JUILLET":7, "AOUT":8, "SEPTEMBRE":9, "OCTOBRE":10, "NOVEMBRE":11, "DÉCEMBRE":12}

def Bissextile(année):
    """Fonction qui reçoit une année (int) en entrée et qui renvoit false si l'année n'est pas bisextile et true si elle l'est"""
    if isinstance(année,int) == False: #test si l'année entrée est un chiffre
        return "Merci de saisir une année en chiffre"
    elif année % 100 != 0 and année % 4 == 0: #test si l'année est diviible par 4 sans finir en 00
        return True
    elif année % 400 == 0: #test si l'année est divisible par 400
        return True
    else:
        return False

def NombreJoursMois(mois, année):
    """Fonction qui reçoit en entrée un mois (int ou string) et une année (int) et qui renvoit le nombre de jours du mois demandé (int)"""
    if isinstance(année,int) == False: #test si l'année entrée est un chiffre
        return "Merci de saisir une année en chiffre"
    elif isinstance(mois,int) == True: #test si le mois indiqué est un chiffre
        if mois < 1 or mois > 12:
            return "Merci de saisir un mois valide (donc entre 1 et 12 où en lettres)"
        else:
            return NombreJoursMoisAnnexe(mois,année)
    elif isinstance(mois,str) == True:
        mois = str.upper(mois) #on met le mois au même format que dans le dico calendrier
        for i in list(calendrier.keys()):
            if mois == i:
                return NombreJoursMoisAnnexe(calendrier[mois],année)
        return "le mois n'est pas valide, soit il est mal écrit soit vous avez inventé un mois, mais sachez que vous pouvez aussi l'écrire en chiffre"
    else:
        return "RAPPEL: la fonction prend en entrée un mois (int ou lettres) et une année (int)"



def NombreJoursMoisAnnexe(mois,année):
    """fonction avec les mêmes entrées/sorties que NombreJoursMois mais là c'est la partie calcul"""
    if mois < 8: #différenciation de cas car avant 8 les mois impairs ont 31 jours et à partir de 8 c'est l'inverse
        if mois % 2 != 0:
                    return 31
        elif mois == 2: #on traite le cas de février grâce à la fonction bissextile
            if Bissextile(année) == True:
                return 29
            else:
                return 28
        else:
            return 30
    if mois > 7:
        if mois % 2 != 0:
            return 30
        else:
            return 31


def DateValide(jour, mois, année):
    """Fonction qui prend en entrée un jour (int), un mois (int ou str) et une année (int) et qui renvoie en sortie True si la date est valide et False sinon"""
    if isinstance(jour,int) == False:
        return "le jour en chiffre entier stp"
    else:
        if jour <= NombreJoursMois(mois,année):
            return True
    return False

#création de la fenêtre principale
MainWindow = tk.Tk()
MainWindow.title("Vérificateur de date.exe")

#création d'un widget Label (texte "Date à vérifier")
Label1 = tk.Label(MainWindow, tk.Text("Date à vérifier"))
Label1.pack(side = "left", padx = 5, pady = 5)

#création d'un widget entry (champ de saisie)
Date = tk.StringVar()
Champ = tk.Entry(MainWindow, textvariable = Date, bg = "chartreuse2", fg = "DarkOrchid 3")
Champ.focus_set
Champ.pack(side = "left", padx = 5, pady = 5)

#création d'un widget Button (bouton valider)
Bouton = tk.Button(MainWindow, text = "valider", command = ProgrammePrincipal)
Bouton.pack(side = "left", padx = 5, pady = 5)

MainWindow.mainloop()

def ProgrammePrincipal():



