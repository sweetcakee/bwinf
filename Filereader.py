from tkinter import filedialog

def getDateiFromUser():
    """
    Startet Dialog mit Nuter welcher den Dateinahmen angeben muss damit dieser geöffnet werden kann
    """
    datei = input("Bitte Geben sie den Titel der Datei ein wenn diese in diesem Ordner ist ansonsten den Pfad: ")
    return datei

def getDateiExplorer():
    datei = filedialog.askopenfilename()
    return datei


def giveNumberOfColours(datei):
    #ändern das wenn mehr als ein zeichen das auch ganze zahl genommen wird
    """
    Gibt die Anzahl der Perlen an welche Verwendet werden sollen welche das erste Zeichen in der txt Datei ist
    """
    d = open(datei,"r", encoding="utf=8")
    r = d.read(1)
    return(r)


def giveLengthOfPearls(datei):
    """
    Gibt die Unterschiedlichen Längen der Perlen in einer Liste zurück
    """
    d = open(datei,"r",encoding="utf=8")
    d.readline()
    r = d.readline()
    pearlLengths = []
    num = ""
    for i in r:
        if i != " " and  i != "\n":
            num = num + str(i)
        else: 
            num = int(num)
            pearlLengths.append(num)
            num = ""

    return pearlLengths



def giveText(datei):
    """
    Gibt den Text welcher Kodiert werden soll zurück
    """
    d = open(datei,"r", encoding="utf=8")
    d.readline()
    d.readline()
    r = d.readline()
    r = r.replace("\n","")
    return r

