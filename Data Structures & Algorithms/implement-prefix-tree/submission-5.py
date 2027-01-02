class Node:
    def __init__(self):
        self.children = {}
        self.end_of_word = False

class PrefixTree:
    def __init__(self):
        self.root = Node()
        
    def insert(self, word: str) -> None:
        current_node = self.root
        for idx, caracter in enumerate(word):
            if caracter in current_node.children.keys():
                current_node = current_node.children[caracter]
            else:
                new_node = Node()
                current_node.children[caracter] = new_node
                current_node = new_node

        current_node.end_of_word = True         
        
    def search(self, word: str) -> bool:
        current_node = self.root
        for idx, caracter in enumerate(word):
            if caracter not in current_node.children.keys():
                return False
            current_node = current_node.children[caracter]
        if current_node.end_of_word:
            return True
        return False

    def startsWith(self, prefix: str) -> bool:
        current_node = self.root
        for idx, caracter in enumerate(prefix):
            if caracter not in current_node.children.keys():
                return False
            current_node = current_node.children[caracter]
        return True        