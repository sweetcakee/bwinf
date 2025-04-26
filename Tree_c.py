import Knot_b as Knot_b
import Stringreader
import Letter 
import Filereader
import Pearl
import heapq
import itertools
import copy
import random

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
        k.weighted_value = i.freq
        leterKnots.append(k)
    leterKnots.sort(key=lambda x: x.value, reverse=False)  # Sortiere aufsteigend nach Häufigkeit
    return leterKnots

def buildWeightedOptimalTree(letters, maxSuccesor, pearls):
    """
    Baut einen k-ary Huffman-Baum mit Berücksichtigung der Perlengewichte
    während des Baumaufbaus
    """
    nodes = []
    for letter in letters:
        k = Knot_b.Knot_b(pearls)
        k.maxSuccessor = maxSuccesor
        k.successor.append(letter)
        k.value = letter.freq
        
        # Erweiterte Gewichtung: Häufigkeit * gewichteter Perlenfaktor
        pearl_weight_factor = sum([(pearls[i] * (0.8 ** i)) for i in range(len(pearls))])
        k.weighted_value = letter.freq * pearl_weight_factor
        nodes.append(k)
    
    # Sortiere nach gewichtetem Wert (niedrigster zuerst)
    nodes.sort(key=lambda x: x.weighted_value)
    
    while len(nodes) > 1:
        # Sammle die k Knoten mit den niedrigsten gewichteten Werten
        groupSize = min(maxSuccesor, len(nodes))
        smallest_nodes = []
        for _ in range(groupSize):
            smallest_nodes.append(nodes.pop(0))
        
        # Erstelle einen neuen inneren Knoten
        parent = Knot_b.Knot_b(pearls)
        parent.maxSuccessor = maxSuccesor
        parent.value = sum(node.value for node in smallest_nodes)
        parent.weighted_value = sum(node.weighted_value for node in smallest_nodes)
        
        # Sortiere Knoten nach Häufigkeit (absteigend)
        smallest_nodes.sort(key=lambda x: x.value, reverse=True)
        
        # Füge die kleinsten Knoten als Kinder hinzu
        for idx, node in enumerate(smallest_nodes):
            parent.successor.append(node)
            node.predecessor = parent
            node.index_in_parent = idx
        
        # Füge den neuen Knoten zurück in die Queue ein
        insert_pos = 0
        while insert_pos < len(nodes) and nodes[insert_pos].weighted_value < parent.weighted_value:
            insert_pos += 1
        nodes.insert(insert_pos, parent)
    
    # Der letzte Knoten ist die Wurzel
    root = nodes[0]
    
    # Erzeuge die Codierung für alle Blätter
    generateCodes(root, [], pearls)
    
    # Optimiere den Baum nach dem Aufbau
    enhancedOptimizeNodeOrder(root, pearls)
    
    # Aktualisiere die Codes nach der Optimierung
    generateCodes(root, [], pearls)
    
    return root

def buildHybridOptimalTree(letters, maxSuccesor, pearls):
    """
    Baut einen k-ary Huffman-Baum mit einer hybriden Strategie, die die 
    Perlengewichte besonders intelligent bei der Baumkonstruktion berücksichtigt
    """
    nodes = []
    
    # Sortiere Perlen nach Kosten (niedrigste zuerst)
    pearl_costs_sorted = sorted([(i, cost) for i, cost in enumerate(pearls)], key=lambda x: x[1])
    
    for letter in letters:
        k = Knot_b.Knot_b(pearls)
        k.maxSuccessor = maxSuccesor
        k.successor.append(letter)
        k.value = letter.freq
        
        # Komplexe Gewichtung: berücksichtige Häufigkeit und Perlenkosten
        weighted_value = letter.freq
        for depth, (pearl_idx, cost) in enumerate(pearl_costs_sorted):
            # Exponentielles Gewicht: je teurer die Perle, desto stärker der Einfluss
            weight_factor = cost * (1.2 ** depth)
            weighted_value *= weight_factor
        
        k.weighted_value = weighted_value
        nodes.append(k)
    
    # Sortiere nach gewichtetem Wert
    nodes.sort(key=lambda x: x.value / x.weighted_value if x.weighted_value > 0 else float('inf'))
    
    while len(nodes) > 1:
        # Sammle die k Knoten mit den niedrigsten gewichteten Werten
        groupSize = min(maxSuccesor, len(nodes))
        smallest_nodes = []
        for _ in range(groupSize):
            smallest_nodes.append(nodes.pop(0))
        
        # Erstelle einen neuen inneren Knoten
        parent = Knot_b.Knot_b(pearls)
        parent.maxSuccessor = maxSuccesor
        parent.value = sum(node.value for node in smallest_nodes)
        parent.weighted_value = sum(node.weighted_value for node in smallest_nodes)
        
        # Sortiere nach Häufigkeit (absteigend)
        smallest_nodes.sort(key=lambda x: x.value, reverse=True)
        
        # Füge die kleinsten Knoten als Kinder hinzu
        for idx, node in enumerate(smallest_nodes):
            parent.successor.append(node)
            node.predecessor = parent
            node.index_in_parent = idx
        
        # Füge den neuen Knoten zurück in die Queue ein
        insert_pos = 0
        while insert_pos < len(nodes) and nodes[insert_pos].value < parent.value:
            insert_pos += 1
        nodes.insert(insert_pos, parent)
    
    # Der letzte Knoten ist die Wurzel
    root = nodes[0]
    
    # Erzeuge die Codierung für alle Blätter
    generateCodes(root, [], pearls)
    
    # Erweiterte Optimierung mit mehreren Durchläufen
    for _ in range(3):
        enhancedOptimizeNodeOrder(root, pearls)
        generateCodes(root, [], pearls)
        
    return root

def enhancedOptimizeNodeOrder(node, pearls):
    """
    Erweiterte Optimierung der Knotenreihenfolge mit mehreren Strategien
    """
    if not node or isinstance(node.successor[0], Letter.Letter):
        return
    
    # Optimiere zuerst rekursiv alle Unterknoten
    for child in node.successor:
        enhancedOptimizeNodeOrder(child, pearls)
    
    if len(node.successor) <= 1:
        return
    
    # Versuche verschiedene Anordnungen und wähle die beste
    best_order = node.successor.copy()
    best_value = evaluateNodeEfficiency(node, pearls)
    
    # Strategie 1: Sortieren nach Häufigkeit (absteigend)
    test_order = sorted(node.successor, key=lambda x: x.value, reverse=True)
    node.successor = test_order
    for idx, child in enumerate(node.successor):
        child.index_in_parent = idx
    value1 = evaluateNodeEfficiency(node, pearls)
    
    if value1 < best_value:
        best_value = value1
        best_order = node.successor.copy()
    
    # Strategie 2: Sortieren nach gewichtetem Wert (falls vorhanden)
    if all(hasattr(child, 'weighted_value') for child in node.successor):
        test_order = sorted(node.successor, key=lambda x: x.weighted_value, reverse=True)
        node.successor = test_order
        for idx, child in enumerate(node.successor):
            child.index_in_parent = idx
        value2 = evaluateNodeEfficiency(node, pearls)
        
        if value2 < best_value:
            best_value = value2
            best_order = node.successor.copy()
    
    # Strategie 3: Optimiere für die ersten paar Knoten besonders
    if len(node.successor) > 2:
        for i in range(min(5, len(node.successor))):
            for j in range(i+1, len(node.successor)):
                test_order = node.successor.copy()
                test_order[i], test_order[j] = test_order[j], test_order[i]
                node.successor = test_order
                for idx, child in enumerate(node.successor):
                    child.index_in_parent = idx
                test_value = evaluateNodeEfficiency(node, pearls)
                
                if test_value < best_value:
                    best_value = test_value
                    best_order = node.successor.copy()
    
    # Setze die beste gefundene Anordnung
    node.successor = best_order
    for idx, child in enumerate(node.successor):
        child.index_in_parent = idx

def evaluateNodeEfficiency(node, pearls):
    """
    Bewertet die Effizienz einer Knotenanordnung basierend auf Wert und Perlenkosten
    """
    total_cost = 0
    
    # Rekursive Hilfsfunktion zur Bewertung der Blattknoten
    def evaluate_leaves(n, depth=0, path=[]):
        nonlocal total_cost
        
        if isinstance(n.successor[0], Letter.Letter):
            letter = n.successor[0]
            letter_cost = letter.freq
            
            # Berechne Kosten basierend auf Pfad und Perlenpreisen
            for i, p in enumerate(path):
                if i < len(pearls):
                    letter_cost *= pearls[i]
            
            total_cost += letter_cost
            return
        
        # Evaluiere alle Kinderknoten
        for i, child in enumerate(n.successor):
            evaluate_leaves(child, depth+1, path + [i])
    
    # Starte die rekursive Bewertung
    evaluate_leaves(node)
    return total_cost

def generateCodes(node, current_code, pearls):
    """
    Erzeugt rekursiv Codes für alle Blätter im Baum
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

def calculateTotalLength(root, pearls, text, letters):
    """
    Berechnet die Gesamtlänge der codierten Nachricht
    """
    # Zuerst die Codes generieren
    generateCodes(root, [], pearls)
    
    # Zähle, wie oft jedes Zeichen im Text vorkommt
    char_freq = {}
    for char in text:
        char_freq[char] = char_freq.get(char, 0) + 1
    
    # Berechne die Länge basierend auf Häufigkeit und Codierung
    messageLength = 0
    for char, freq in char_freq.items():
        letter = next((l for l in letters if l.leter == char), None)
        if letter and letter.codierung:
            # Berechne die Länge der Codierung für diesen Buchstaben
            char_length = 0
            for code_value in letter.codierung:
                char_length += pearls[code_value]
            
            # Multipliziere mit der Häufigkeit
            messageLength += char_length * freq
    
    return messageLength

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
    Gibt die Codetabelle zurück
    """
    for i in letters:
        i.giveContent()

def createOptimalTree(text, pearls_lengths):
    """
    Hauptfunktion zum Erstellen eines optimalen Baums
    """
    letters = Stringreader.getSigns(text)
    
    # Verwende nur die beiden fortgeschrittenen Algorithmen
    weighted_tree = buildWeightedOptimalTree(letters, len(pearls_lengths), pearls_lengths)
    hybrid_tree = buildHybridOptimalTree(letters, len(pearls_lengths), pearls_lengths)
    
    # Generiere Codes für beide Bäume
    generateCodes(weighted_tree, [], pearls_lengths)
    generateCodes(hybrid_tree, [], pearls_lengths)
    
    # Berechne Gesamtlängen
    weighted_length = calculateTotalLength(weighted_tree, pearls_lengths, text, letters)
    hybrid_length = calculateTotalLength(hybrid_tree, pearls_lengths, text, letters)
    
    # Wähle den Baum mit der kürzesten Gesamtlänge
    if weighted_length <= hybrid_length:
        print("Gewichteter Huffman-Algorithmus liefert das beste Ergebnis:", weighted_length)
        return weighted_tree, letters
    else:
        print("Hybrid-Huffman-Algorithmus liefert das beste Ergebnis:", hybrid_length)
        return hybrid_tree, letters

def optimizedBuildTree(text, pearls):
    """
    Optimierter Baumalgorithmus für Tree_c
    """
    root, letters = createOptimalTree(text, pearls)
    return root, letters