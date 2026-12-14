class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class WordDictionary:

    def __init__(self):
        self.root=TrieNode()
        

    def addWord(self, word: str) -> None:
        curr = self.root
        for w in word:
            if w not in curr.children:
                curr.children[w] = TrieNode()
            curr = curr.children[w]
        curr.endOfWord = True
        

    def search(self, word: str) -> bool:

        curr = self.root

        def dfs(curr,i):
            for j in range(i,len(word)):
                if word[j]==".":
                    for currWords in curr.children.keys():
                        if dfs(curr.children[currWords],j+1):
                            return True
                
                else:
                    if word[j] not in curr.children:
                        return False
                    curr = curr.children[word[j]]
            return curr.endOfWord
                

        return dfs(curr,0)

            
        
