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
    
    def addNewSuccessor(self):
        """
        Fügt einen Neuen Nachfolger Hinzu
        """
        newKnot = Knot_b(self.pearlLengths)
        newKnot.successor.append(self)
        newKnot.maxSuccessor = self.maxSuccessor
        newKnot.value = self.value
        self.predecessor.successor[self.predecessor.getPositionOfKnot(self)] = newKnot 
        self.predecessor = newKnot
        
    def appendSuccessor(self, knot):
        """
        Fügt einen Weiteren Nachfollger Hinzu solange noch ein Pfad Frei ist
        """
        if len(self.successor)>0 :
            
            if  not isinstance(self.successor[0],Letter.Letter):
                if len(self.successor) <= self.maxSuccessor:
                    self.successor.append(knot)
                    knot.predecessor = self
                else:
                    print("fehler Knoten ist Voll")
            else:
                self.addNewSuccessor()
                self.predecessor.successor.append(knot)
                knot.predecessor = self.predecessor
        else:
            if len(self.successor) <= self.maxSuccessor:
                    self.successor.append(knot)
                    knot.predecessor = self
        
    def getPositionOfKnot(self,knot):
        """
        Gibt die Position des Knotesn in der Liste der Nachfollgern zurück
        """
        return(self.successor.index(knot))

    def getValueFor(self,branch):
        """
        gibt die Länge der Perle für den Branch zurück
        """
        return self.pearlLengths[branch]

    def createCode(self,cod = None):
        """
        erstellt die Codierung für dei einzelnen Zeichen je nach dem an welchen
        Nachfolger weitergegeben wird wird eine ander Farbe zugeordnet welche man aus der Methode getColour bekommt die in der Gleichen Klasse steht
        """
        if cod == None:
            cod = []
        codAlt = cod.copy()
        #Nächsten 2 Zeilen sind dazu da damit wenn der Knoten nur den Buchsatben enthält die Codierung nicht verändert wird
        if isinstance(self.successor[0],Letter.Letter):
            self.successor[0].createCode(cod) 
        else:               
            for i in range(len(self.successor)):
                cod = codAlt.copy()
                codNew = self.getColour(i)
                cod.append(codNew)
                self.successor[i].createCode(cod)
        pass

    

    def getColour(self,num):
        """
        gibt je nach eingabe eine ander Farbe zurück soblad die eingabe gröser als 11 ist werden die Farben nur noch durchnummeriert
        """
        if num == 0:
            return "red"
        elif num == 1:
            return "green"
        elif num == 2:
            return "blue"
        elif num == 3:
            return "yellow"
        elif num == 4:
            return "purple"
        elif num == 5:
            return "orange"
        elif num == 6:
            return "pink"
        elif num == 7:
            return "brown"
        elif num == 8:
            return "gray"
        elif num == 9:  
            return "cyan"
        elif num == 10:
            return "magenta"
        elif num == 11:
            return "lime"
        else:
            return "colour" + num