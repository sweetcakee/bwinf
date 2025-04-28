
class Letter():
    """
    Objekte der Klasse Letter stellen die Einzelnen Buchstaben da und speichern auch deren Codierung 
    """
    def __init__(self,leternew):
        self.leter = leternew
        self.freq = 0
        self.codierung = None
    pass

    
    def giveContent(self):
        """
        Gibt den Buchstaben und seine Codierung auf der Console aus
        """
        print(self.leter," = ",end="")
        for i in self.codierung:
            print(" ",i," ",end="")
        print("")