class Solution:
    def singleNumber(self, nums: List[int]) -> int:
      freq=Counter(nums)
      least=min(freq,key=freq.get)
      return least