import Letter

def getSigns(text):
    """
    Buchstaben des Textes werden mit ihrer Häufigkeit herausgeschrieben
    """
    alreadyUsed = []
    listOfLeter = []
    for i in text:
        active = i
        if active not in alreadyUsed:
            l = Letter.Letter(active)
            alreadyUsed.append(active)
            for j in text:
                if j == active:
                    l.freq = l.freq + 1
            listOfLeter.append(l)
    listOfLeter.sort(key=lambda x: x.freq, reverse=False)
    return listOfLeter
