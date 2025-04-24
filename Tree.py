import Stringreader
import Knot
import Pearl
import Filereader


def createLetters(text):
    """
    Erstellt eine Liste mit den einzelnen buchstaben 
    darin wurde nur der Übersichtlichkeit nocheinmal in diese Klasse gepackt eigentliche Methode steht in Stringreader
    """
    letters = Stringreader.getSigns(text)
    return letters


def createKnots(letters):
    """
    erstellt eine Liste an Knoten nach dem Vorbild der Liste and Buchstaben um diese dann zum erstellen eines Baumes zu verwenden
    """
    knots = []
    for i in letters:
        k = Knot.Knot(i,i.freq)
        knots.append(k)
    return knots


def getLengthOfCodedMessage(letters):
    """
    Gibt die gemsamte Länge der Codierten Nachricht aus
    """
    num = 0
    for i in letters:
        num = num + i.freq * len(i.codierung)
    return num

def getFreqOfPearls(messageCoded):
    """
    Gibt eine Liste mit den Perlen zurück die Objekte der Liste Pearl enthalten die Farbe und die Häufigkeit
    """
    alreadyUsed = []
    listOfPearls = []
    for i in messageCoded:
        active = i
        if active not in alreadyUsed:
            l = Pearl.Pearl(active)
            alreadyUsed.append(active)
            for j in messageCoded:
                if j == active:
                    l.freq = l.freq + 1
            listOfPearls.append(l)
    listOfPearls.sort(key=lambda x: x.freq, reverse=True)
    return listOfPearls


def getLowestValue(knots,branches):
    """
    gibt die n Knoten mit den geringesten Werten in einer Liste zurück
    """
    lowestLeters = []
    knots.sort(key=lambda x: x.value, reverse=False)
    if len(knots) > branches:
        for i in range(branches):
            lowestLeters.append(knots[i])
    else:
        for i in range(len(knots)):
            lowestLeters.append(knots[i])
    return lowestLeters


def cutFromList(cutFrom,toCut):
    """
    Hier wird ein ein Neuer Knoenten eingefügt und der Inhalt des Knoten wird entfernt damit keine doppluingen entstehn
    """
    for i in range(len(cutFrom)):
        if cutFrom[i] == toCut.content[0]:
            cutFrom[i] = toCut
#Merke: an dieser Teil nicht selber geschrieben erkläreung einmal Chat anders mal Stackoverflow
    cutFrom = [item for item in cutFrom if item not in toCut.content]
    return cutFrom


def createKnot(lowestLeters):
    """
    Erstellt einen neunen Knoten welcher alle Knoten aus der aus der Methode getLowestLeters enthält und deren gesamten wert als eingenen Wert hatt
    """
    valueNew = sum(lowestLeters[i].value for i in range(len(lowestLeters)))
    newKnot = Knot.Knot(lowestLeters[0],valueNew)
    lowestLeters.remove(lowestLeters[0])
    for i in lowestLeters:
        newKnot.addContent(i)
    return newKnot


def createCode(knots):
    """
    Ertstellt die Codierung in dem bei der Wurzel des Baums die Methode createCode aufgerufen wird
    """
    knots[0].createCode()


def buildTree(knots, colours):
    """
    erstellt den Baum
    """
    while(len(knots)!= 1):
        lowestLeters = getLowestValue(knots,colours)
        knot = createKnot(lowestLeters)
        knots = cutFromList(knots,knot)
    return(knots)


def codeMessage(text,letters):
    """
    Codiert die Nachricht
    """
    codierung = []
    for i in range(len(text)):
        for o in range(len(letters)):
            if text[i] == letters[o].leter:
                for j in letters[o].codierung:
                    codierung.append(j)
    return(codierung)


def decodeMessage(message,letters):
    """
    decodiert die Nachricht
    """
    comparison = []
    original = ""
    for i in message:
        comparison.append(i)
        for j in letters:
            if j.codierung ==  comparison:
                original += j.leter
                comparison = []
    return original


def giveCode(letters):
    """
    gibt die Codetabelle zurück
    """
    for i in letters:
        i.giveContent()



def getLengtOfMessageInMM(pearlsFinish,datei):
    """
    Gibt die länge der Nachricht in mm zurück
    """
    pearls = Filereader.giveLengthOfPearls(datei)
    length = 0
    for i in range(len(pearlsFinish)):
        length = length + pearlsFinish[i].freq * pearls[i]
    
    #print("Länge der Nachricht = " ,length,"mm")
    return length