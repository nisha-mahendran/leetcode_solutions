# Last updated: 12/20/2026, 1:53:58 PM
1class Trie:
2
3    def __init__(self):
4        self.children={}
5        self.isEnd=False
6
7    def insert(self, word: str) -> None:
8        node=self 
9        for char in word : 
10            if char not in node.children:
11                node.children[char]=Trie()
12            node=node.children[char]
13        node.isEnd=True
14        
15    def search(self, word: str) -> bool:
16        node=self
17        for char in word:
18            if char not in node.children:
19                return False
20            node=node.children[char]
21        return node.isEnd
22    
23    def startsWith(self, prefix: str) -> bool:
24        node=self
25        for char in prefix:
26            if char not in node.children:
27                return False
28            node=node.children[char]
29        return True
30        
31# Your Trie object will be instantiated and called as such:
32# obj = Trie()
33# obj.insert(word)
34# param_2 = obj.search(word)
35# param_3 = obj.startsWith(prefix)