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
        
    #def appendSuccessor(self, knot):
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
        
    #def getPositionOfKnot(self,knot):
        """
        Gibt die Position des Knotesn in der Liste der Nachfollgern zurück
        """
        return(self.successor.index(knot))

    #def getValueFor(self,branch):
        """
        gibt die Länge der Perle für den Branch zurück
        """
        return self.pearlLengths[branch]

    

    