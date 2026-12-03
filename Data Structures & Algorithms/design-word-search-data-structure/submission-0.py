class TrieNode:
    def __init__(self):
        self.children={}
        self.word = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        cur = self.root

        for w in word:
            if w not in cur.children:
                cur.children[w] = TrieNode()
            cur = cur.children[w]
        cur.word = True
                                                                

    def search(self, word: str) -> bool:
        cur = self.root


        def dfs(index,root):
            cur=root
            for i in range(index,len(word)):
                if word[i]==".":
                    for val in cur.children.values():
                        if dfs(index+1,val):
                            return True
                        return False
                
                else:
                    if word[i] not in cur.children:
                        return False
                    cur  = cur.children[word[i]]
            return cur.word
        return dfs(0,cur)
