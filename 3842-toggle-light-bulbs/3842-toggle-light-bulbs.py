class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hashset=set()
        for i in bulbs:
            if i in hashset:
                hashset.remove(i)
            else:
                hashset.add(i)
        return sorted((hashset))