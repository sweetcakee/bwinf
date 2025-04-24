import Knot_b as Knot_b
import Stringreader
import Letter 
import Filereader
import Pearl

# Übernehme die meisten Funktionen direkt von Tree_b
def createLeterKnots(letters, maxSuccesor, pearls):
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

def calculateNewValue(knotOld, knotInsert, pearls):
    """
    Berechnet die Neue Länge des Baums sollte der Knoten an der Stelle eingefügt werden
    """
    value = 0
    if len(knotOld.successor) <= 0:
        value = knotOld.getValueFor(len(knotOld.successor))
    else:
        if isinstance(knotOld.successor[0], Letter.Letter):
            value = knotOld.value + (pearls[0]*knotOld.value) + (pearls[1]*knotInsert.value)
        else:
            value = knotOld.getValueFor(len(knotOld.successor))
    return value

def appendTreeByOne(freeKnots, leterKnots, pearls):
    """
    Fügt einen weiters Zeichen zum Baum hinzu - optimierte Version für Tree_c
    """
    # Vereinfachte Berechnung der Knotentiefe
    depths = {}
    for i, node in enumerate(freeKnots):
        # Tiefe berechnen: Zähle die Vorgänger bis zur Wurzel
        depth = 0
        current = node
        while getattr(current, 'predecessor', None) is not None:
            depth += 1
            current = current.predecessor
        depths[i] = depth
    
    # Finde die kleinste Tiefe
    min_depth = min(depths.values()) if depths else 0
    
    # Sammle alle Knoten mit minimaler Tiefe
    min_depth_nodes = [freeKnots[i] for i, d in depths.items() if d == min_depth]
    
    # Unter diesen Knoten finde den mit dem kleinsten Wert nach calculateNewValue
    lowest = float('inf')
    k = None
    for node in min_depth_nodes:
        value = calculateNewValue(node, leterKnots[0], pearls)
        if value < lowest:
            lowest = value
            k = node
    
    # Rest wie in der ursprünglichen Implementierung
    k.appendSuccessor(leterKnots[0])
    if len(k.successor) == k.maxSuccessor:
        freeKnots.remove(k)
    if leterKnots[0] not in freeKnots:
        freeKnots.append(leterKnots[0])
    leterKnots.remove(leterKnots[0])

# Übernehme restliche Funktionen unverändert
def codeMessage(text, letters):
    """Codiert die Nachricht"""
    codierung = []
    for i in range(len(text)):
        for o in range(len(letters)):
            if text[i] == letters[o].leter:
                for j in letters[o].codierung:
                    codierung.append(j)
    return(codierung)

def decodeMessage(message, letters):
    """decodiert die Nachricht"""
    comparison = []
    original = ""
    for i in message:
        comparison.append(i)
        for j in letters:
            if j.codierung == comparison:
                original += j.leter
                comparison = []
    return original

def getFreqOfPearls(text, Letters):
    """Gibt Liste mit Perlen zurück"""
    messageCoded = codeMessage(text, Letters)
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

def getLengtOfMessageInMM(pearlsFinish, pearls):
    """Gibt Länge der Nachricht in mm zurück"""
    length = 0
    for i in range(len(pearlsFinish)):
        length = length + pearlsFinish[i].freq * pearls[i]
    return length

def giveCode(letters):
    """
    gibt die Codetabelle zurück
    """
    for i in letters:
        i.giveContent()
