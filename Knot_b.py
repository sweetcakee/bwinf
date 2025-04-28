import Letter

class Knot_b():
    "Knoten welcher auf zweiten Lösungsweg zugeschnitten ist"
    def __init__(self,pearlLengths):
        self.successor = [] #Nachfolger
        self.maxSuccessor = None #Anzahl an maximalen Nachfolgern
        self.value = None #Gewicht des Pfades
        self.predecessor = None  #Vorgänger Knoten
        self.pearlLengths = pearlLengths
        pass
    

    

    