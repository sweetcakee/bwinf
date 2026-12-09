# ☾ bwinf: encoding messages with pearls

My solution to **Task 1** of the 2nd round of the **Bundeswettbewerb Informatik** (Germany's national computer science competition).

### ✦ the problem
A message has to be encoded as a chain of pearls. There are several pearl colours, and each colour has a **different length**. Every letter gets a code made of pearls, and the goal is the **shortest possible chain** for the whole message.

This is a variant of Huffman coding with **unequal letter costs**: a normal Huffman code assumes every symbol costs the same. Here, longer pearls are more expensive, so the tree has to account for that.

### ❅ my approach
- count how often each letter appears in the message
- build a **k-ary Huffman tree** (k = number of pearl colours), weighting nodes by letter frequency *and* pearl lengths
- optimise the order of the children so the most frequent letters get the cheapest (shortest) pearls
- calculate the total length of the chain and print the code for every letter

The full write-up (in German) is in [`bwinf_NinaH_Aufgabe1.pdf`](bwinf_NinaH_Aufgabe1.pdf).

### ✧ how to run
```bash
python Run.py
```
A file dialog opens. Pick one of the examples in [`test_files/`](test_files). The program prints the total length of the message in mm and the pearl code for each letter.

**Input format**
```
<number of pearl colours>
<length of each pearl, separated by spaces>
<the message>
```

### ⋆ files
| file | what it does |
|---|---|
| `Run.py` | entry point |
| `Tree_c.py` | builds and optimises the k-ary tree, calculates the length |
| `Knot_b.py` | tree node |
| `Letter.py`, `Pearl.py` | letters with their frequency and code, pearl colours |
| `Filereader.py`, `Stringreader.py` | read the input file and count letters |

<sub>made with ☾ and python</sub>
