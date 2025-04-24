import Tree as t
import Filereader
import Tree_b as tb
import Tree_c as tc
import Stringreader # Importiere Stringreader direkt


def runA(datei):
    """
    Führt Code für die Teilaufgabe a) aus
    """
    text = Filereader.giveText(datei)
    letters = t.createLetters(text)
    colours = Filereader.giveNumberOfColours(datei)
    knots = t.createKnots(letters)
    knots = t.buildTree(knots,int(colours))
    t.createCode(knots)
    
    coded = t.codeMessage(text,letters)
    pearls = t.getFreqOfPearls(coded)
    length = t.getLengtOfMessageInMM(pearls,datei)
    return length,letters

#def runB(datei):
    """
    Führt Code für Telaufgabe b) aus
    """
    text = Filereader.giveText(datei)
    pearls = Filereader.giveLengthOfPearls(datei)
    letters = tb.Stringreader.getSigns(text)
    leterKnots = tb.createLeterKnots(letters,len(pearls),pearls)
    tree = []
    root = tb.Knot_b.Knot_b(pearls)
    root.maxSuccessor = len(pearls)
    tree.append(root)
    freeKnots = tree
    while len(leterKnots)>0:
        tb.appendTreeByOne(freeKnots,leterKnots,pearls)
    root.createCode()
    length = tb.getLengtOfMessageInMM(tb.getFreqOfPearls(text,letters),pearls)
    return length,letters

def runC(datei):
    """
    Führt Code für Teilaufgabe c) aus - mit ebenenweisem Baumaufbau
    """
    text = Filereader.giveText(datei)
    pearls = Filereader.giveLengthOfPearls(datei)
    letters = tc.Stringreader.getSigns(text)
    leterKnots = tc.createLeterKnots(letters, len(pearls), pearls)
    tree = []
    root = tc.Knot_b.Knot_b(pearls)
    root.maxSuccessor = len(pearls)
    tree.append(root)
    freeKnots = tree
    while len(leterKnots) > 0:
        tc.appendTreeByOne(freeKnots, leterKnots, pearls)
    root.createCode()
    length = tc.getLengtOfMessageInMM(tc.getFreqOfPearls(text, letters), pearls)
    return length, letters
    
    
datei = Filereader.getDateiExplorer()
lengthA, lettersA = runA(datei)
#lengthB, lettersB = runB(datei)
lengthC, lettersC = runC(datei)

#minLength = min(lengthA, lengthB, lengthC)
#if minLength == lengthA:
#    t.giveCode(lettersA)
#    print("Länge der Nachricht = ", lengthA, "mm (Tree A)")
#elif minLength == lengthB:
#    t.giveCode(lettersB)
#    print("Länge der Nachricht = ", lengthB, "mm (Tree B)")
#else:
#    t.giveCode(lettersC)
#    print("Länge der Nachricht = ", lengthC, "mm (Tree C)")


tc.giveCode(lettersC)
print("Länge der Nachricht = ", lengthC, "mm (Tree C)")

#t.giveCode(lettersB)
#print("Länge der Nachricht = ", lengthB, "mm (Tree B)")