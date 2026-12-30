class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        large = max(candies)
        result = []
        for i in range(len(candies)):
            if candies[i] + extraCandies < large:
                result.append(False)
            else:
                result.append(True)
        return result
        