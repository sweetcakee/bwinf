import Filereader
import Tree_c as tc
import Stringreader # Importiere Stringreader direkt

def runC(datei):
    """
    Führt Code für Teilaufgabe c) aus - mit optimiertem k-ary Huffman-Baum
    """
    text = Filereader.giveText(datei)
    pearls = Filereader.giveLengthOfPearls(datei)
    
    # Verwende die neue super-optimierte Baumkonstruktion
    root, letters = tc.optimizedBuildTree(text, pearls)
    
    # Berechne die Länge mit der zuverlässigen calculateTotalLength-Methode
    length = tc.calculateTotalLength(root, pearls, text, letters)
    
    return length, letters
    
datei = Filereader.getDateiExplorer()
lengthC, lettersC = runC(datei)

print("Länge der Nachricht mit Tree C: ", lengthC, "mm")
tc.giveCode(lettersC)
