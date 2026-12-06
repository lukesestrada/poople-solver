from collections import deque 
import argparse 
from pathlib import Path

#################################################################################
#                    1) DATA LOADING
#################################################################################

DATA_DIR = Path(__file__).parent / "data"

def load_words(path=DATA_DIR / "enable1_words.txt",
               extra=(DATA_DIR / "candidates.txt",),
               length=4):
    """Read a word file plus any extra files -> return a set of lowercase words."""
    words = set()
    for p in (path, *extra):
        with open(p, encoding="utf-8") as f:
            for line in f:
                w = line.strip().lower()
                if w.isalpha() and len(w) == length:
                    words.add(w)
    return words

#################################################################################
#                    2) TREE AND NODE CLASSES
#################################################################################

class Node():
    def __init__(self, word: str) -> None:
        self.word = word
        self.children = []
        self.parent = None
        self.depth = 0

class Tree():

    def __init__(self, word: str) -> None:
        self.root = Node(word)
        self.frontier = deque([self.root])

    def add_child(self, parent: Node, child: Node) -> None:
        parent.children.append(child)
        child.parent = parent 
        child.depth = parent.depth + 1 

#################################################################################
#                    3) SEARCH FUNCTION
#################################################################################

def search(start_word: str, words: set[str]) -> Tree: 

    #bad input handling 
    if len(start_word) != 4:
        raise ValueError(f"Start word '{start_word}' must be 4 letters long.")
    if not start_word.islower():
        raise ValueError(f"Start word {start_word} needs to be all lower case")
    if start_word not in words:
            raise ValueError(f"Start word '{start_word}' not in word list.")

    tree = Tree(start_word)
    seen = set()
    seen.add(start_word)

    while tree.frontier: #while frontier not empty 

        curr_node = tree.frontier.popleft() #get oldest node

        for i in range(4): 
            for letter in "abcdefghijklmnopqrstuvwxyz":
                new_word = curr_node.word[0:i] + letter + curr_node.word[i+1:]

                if new_word == "poop":
                    path = [new_word]

                    #traverse back up path 
                    while not curr_node is None: 
                        path.append(curr_node.word)
                        curr_node = curr_node.parent
                    
                    return path[::-1] 

                elif new_word in words and new_word not in seen:
                    
                    new_node = Node(new_word)
                    tree.add_child(curr_node, new_node)
                    tree.frontier.append(new_node)
                    seen.add(new_word)

    return None # no path found  

#################################################################################
#                    4) INPUT PARSING
#################################################################################

def parse_args(): 
    parser = argparse.ArgumentParser(description="Poople solver")
    parser.add_argument("start", help="four letter starting word")

    return parser.parse_args()

#################################################################################
#                    5) MAIN
#################################################################################

def main():
    args = parse_args()
    start_word = args.start 
    words = load_words()
    path = search(start_word, words)

    if path is None:
        print(f"There is no path from {start_word} to poop")
    else:
        print()
        print(f"Optimal path is {len(path)-1} step(s).")
        print(f"Optimal trajectory: ")
        print(" -> ".join(path))
        print()

if __name__ == "__main__":

    main()