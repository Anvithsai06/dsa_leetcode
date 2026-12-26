class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        seen=[]
        for i in bulbs:
            if i not in seen and bulbs.count(i)%2!=0:
                seen.append(i)
        return sorted(seen)
