import Knot_b as Knot_b
import Stringreader
import Letter 
import Filereader
import Pearl



def createLeterKnots(letters,maxSuccesor,pearls):
    """
    Erstellt list mit Knoten welche die Zeichen enthalten
    """
    leterKnots = []
    for i in letters:
        k = Knot_b.Knot_b(pearls)
        k.maxSuccessor = maxSuccesor
        k.successor.append(i)
        k.value = i.freq
        leterKnots.append(k)
    leterKnots.sort(key=lambda x: x.value, reverse = True)
    return leterKnots

def calculateNewValue(knotOld,knotInsert,pearls):
    """
    Berechnet die Neue Länge des Bau,s sollte der Knoten an der Stelle eingefügt werden
    """
    value = 0
    if len(knotOld.successor) <= 0:
        value = knotOld.getValueFor(len(knotOld.successor))
    else:
        if isinstance(knotOld.successor[0],Letter.Letter):
            value = knotOld.value + (pearls[0]*knotOld.value) + (pearls[1]*knotInsert.value)
        else:
            value = knotOld.getValueFor(len(knotOld.successor))
    return value

def appendTreeByOne(freeKnots,leterKnots,pearls):
    """
    Fügt einen weiters Zeichen zum Baum hinzu
    """
    lowest = 1000000000 #Hoher Wert für Rechnung
    k = None
    for i in freeKnots:
        value = calculateNewValue(i,leterKnots[0],pearls)
        if value < lowest:
            lowest = value
            k = i
    k.appendSuccessor(leterKnots[0])
    if len(k.successor) == k.maxSuccessor:
        freeKnots.remove(k)
    if leterKnots[0]not in freeKnots:
        freeKnots.append(leterKnots[0])
    leterKnots.remove(leterKnots[0])
    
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

def getFreqOfPearls(text,Letters):
    """
    Gibt eine Liste mit den Perlen zurück die Objekte der Liste Pearl enthalten die Farbe und die Häufigkeit
    """
    messageCoded = codeMessage(text,Letters)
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

def getLengtOfMessageInMM(pearlsFinish,pearls):
    """
    Gibt die länge der Nachricht in mm zurück
    """
    length = 0
    for i in range(len(pearlsFinish)):
        length = length + pearlsFinish[i].freq * pearls[i]

    #print("Länge der Nachricht = " ,length,"mm")
    return length



    
