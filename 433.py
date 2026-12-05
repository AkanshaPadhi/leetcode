class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        bank=set(bank)
        if endGene not in bank:
            return -1
        q=deque([(startGene,0)])
        visited={startGene}
        genes=['A','C','G','T']
        while q:
            curr,steps=q.popleft()
            if curr==endGene:
                return steps
            for i in range(0,8):
                for gene in genes:
                    newgene=curr[:i]+gene+curr[i+1:]
                    if newgene in bank and newgene not in visited:
                        visited.add(newgene)
                        q.append([newgene,steps+1])
        return -1

