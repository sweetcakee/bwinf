
class Letter():
    """
    Objekte der Klasse Letter stellen die Einzelnen Buchstaben da und speichern auch deren Codierung 
    """
    def __init__(self,leternew):
        self.leter = leternew
        self.freq = 0
        self.codierung = None
    pass

    def getFreq(self):
        """
        gibt die Häufigketi des Buchstabens in der Nachricht zurück
        """
        return(self.freq)
    pass
    
    
    def createCode(self,cod):
        """
        speichert die Hereingegebene Codierung als die des Buchstabens um diese Später wieder geziehlt abfragen zu können
        """
        self.codierung = cod.copy()
    
    
    def giveContent(self):
        """
        Gibt den Buchstaben und seine Codierung auf der Console aus
        """
        print(self.leter," = ",end="")
        for i in self.codierung:
            print(" ",i," ",end="")
        print("")
