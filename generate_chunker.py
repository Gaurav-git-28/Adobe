import nltk
import pickle

grammar = r"""
    NP: {<DT>?<JJ>*<NN.*>}   # Noun Phrase
    VP: {<VB.*><NP|PP|CLAUSE>+$}  # Verb Phrase
"""

chunker = nltk.RegexpParser(grammar)

with open("english.pickle", "wb") as f:
    pickle.dump(chunker, f)

print("english.pickle has been created successfully.")
