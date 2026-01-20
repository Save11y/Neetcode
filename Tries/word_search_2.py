class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord =  False

    def add_word(self, word):
        cur = self
        for i in range(len(word)):
            if word[i] in cur.children:
                cur = cur.children[word[i]]
            else:
                cur.children[word[i]] = TrieNode()
                cur = cur.children[word[i]]
        cur.endOfWord = True

    def find_word(self, word):
        cur = self
        for i in range(len(word)):
            if word[i] not in cur.children:
               
                    
                if word[i] in cur.children:
                    cur = cur.children[word[i]]
                    
                else:
                    cur.children[word[i]] = TrieNode()
                    cur = cur.children[word[i]]

                return False
            else:
                cur = cur.children[word[i]]
        if cur.endOfWord:
            print('The word ' + word + ' is preseneted')
            return True
        print(word + " is in Trie, but it's not marked as a word")
        return False
class Solution:
    def findWords(self, board, words):
        ROWS, COLS = len(board), len(board[i])
        #Variables
        root = TrieNode()
        cur = root
        res = []

        # Adding all the words from "words" to Trie
        for word in words:
            root.add_word(word)

        #Searching in the matrix
        def dfs(depth, word):
            if depth == len(word):
                res.append(word)
                return 


            
        
        print(root.find_word('bac'))
        root.add_word("bac")
        print(root.find_word("bac")
        res = []
        
        
        return res

sol = Solution()
BOARD = [
  ["a","b","c","d"],
  ["s","a","a","t"],
  ["a","c","k","e"],
  ["a","c","d","n"]
]

WORDS = ["bat", "cat", "back", "backend", "stack"]
sol.findWords(BOARD, WORDS)
