import Letter

class Knot():
    """
    Objekte dieser Klasse werden in dem Baum gespeichert und Stellen das Grundgerüst dar
    """
    def __init__(self,contentNew, value):
        self.content = []
        self.content.append(contentNew) #Inhalt
        self.value = value #Wert des Knoten
        self.maxSuccessor = 1
        pass
    
    
    def createCode(self,cod = None):
        """
        erstellt die Codierung für dei einzelnen Zeichen je nach dem an welchen
        Nachfolger weitergegeben wird wird eine ander Farbe zugeordnet welche man aus der Methode getColour bekommt die in der Gleichen Klasse steht
        """
        if cod == None:
            cod = []
        codAlt = cod.copy()
        #Nächsten 2 Zeilen sind dazu da damit wenn der Knoten nur den Buchsatben enthält die Codierung nicht verändert wird
        if isinstance(self.content[0],Letter.Letter):
            self.content[0].createCode(cod) 
        else:               
            for i in range(len(self.content)):
                cod = codAlt.copy()
                codNew = self.getColour(i)
                cod.append(codNew)
                self.content[i].createCode(cod)
        pass

    
    def addContent(self,newContent):
        """
        Fügt neuen Inhalt in den Knoten ein
        """
        self.content.append(newContent)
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


