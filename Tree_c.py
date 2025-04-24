import Knot_b as Knot_b
import Stringreader
import Letter 
import Filereader
import Pearl
import heapq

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
    leterKnots.sort(key=lambda x: x.value, reverse = False)  # Sortiere aufsteigend nach Häufigkeit
    return leterKnots

def buildOptimalTree(letters, maxSuccesor, pearls):
    """
    Baut einen optimalen k-ary Huffman-Baum unter Berücksichtigung der Perlengewichte
    """
    # Prioritätswarteschlange (min-heap) mit allen Knoten, sortiert nach Wert
    nodes = createLeterKnots(letters, maxSuccesor, pearls)
    
    # Solange wir mehr als einen Knoten haben
    while len(nodes) > 1:
        # Sammle die k Knoten mit den niedrigsten Werten (oder weniger, falls nicht genug vorhanden)
        groupSize = min(maxSuccesor, len(nodes))
        smallest_nodes = []
        for _ in range(groupSize):
            smallest_nodes.append(nodes.pop(0))
        
        # Erstelle einen neuen inneren Knoten
        parent = Knot_b.Knot_b(pearls)
        parent.maxSuccessor = maxSuccesor
        parent.value = sum(node.value for node in smallest_nodes)
        
        # Füge die kleinsten Knoten als Kinder hinzu, in aufsteigender Reihenfolge der Gewichte
        # Die häufigsten Zeichen bekommen die günstigsten Perlen
        for idx, node in enumerate(smallest_nodes):
            parent.successor.append(node)
            node.predecessor = parent
            node.index_in_parent = idx  # Speichere den Index für die Codierung
        
        # Füge den neuen Knoten zurück in die Queue ein
        # Finde die richtige Position basierend auf dem Wert
        insert_pos = 0
        while insert_pos < len(nodes) and nodes[insert_pos].value < parent.value:
            insert_pos += 1
        nodes.insert(insert_pos, parent)
    
    # Der letzte Knoten ist die Wurzel
    root = nodes[0]
    
    # Erzeuge die Codierung für alle Blätter
    generateCodes(root, [], pearls)
    
    return root

def generateCodes(node, current_code, pearls):
    """
    Erzeugt rekursiv Codes für alle Blätter im Baum,
    wobei die Perlengewichte berücksichtigt werden
    """
    if isinstance(node.successor[0], Letter.Letter):
        # Dies ist ein Blatt mit einem Buchstaben
        letter = node.successor[0]
        letter.codierung = current_code.copy()
        return
    
    # Dies ist ein innerer Knoten
    for i, child in enumerate(node.successor):
        # Füge den aktuellen Index als nächsten Code hinzu
        child_code = current_code + [i]
        generateCodes(child, child_code, pearls)

# Ersetze die ursprüngliche Baumaufbaulogik in deiner Run-Funktion
def optimizedBuildTree(text, pearls):
    """
    Optimierter Baumalgorithmus für Tree_c
    """
    letters = Stringreader.getSigns(text)
    root = buildOptimalTree(letters, len(pearls), pearls)
    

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

def getFreqOfPearls(text, letters):
    """
    Gibt eine Liste mit den Perlen zurück die Objekte der Liste Pearl enthalten die Farbe und die Häufigkeit
    """
    messageCoded = codeMessage(text, letters)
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

def codeMessage(text, letters):
    """
    Codiert die Nachricht
    """
    codierung = []
    for i in range(len(text)):
        for o in range(len(letters)):
            if text[i] == letters[o].leter:
                for j in letters[o].codierung:
                    codierung.append(j)
    return codierung

def giveCode(letters):
    """
    gibt die Codetabelle zurück
    """
    for i in letters:
        i.giveContent()