class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        wordList=set(wordList)
        if endWord not in wordList:
            return 0
        q=deque([(beginWord,1)])
        visited={beginWord}
        while q:
            curr,steps=q.popleft()
            if curr==endWord:
                return steps
            for i in range(len(beginWord)):
                for j in range(97,123):
                    newWord=curr[:i]+chr(j)+curr[i+1:]
                    if newWord in wordList and newWord not in visited:
                        visited.add(newWord)
                        q.append((newWord,steps+1))
        return 0                
                          
