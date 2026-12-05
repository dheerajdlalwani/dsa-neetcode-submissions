class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        length = len(numbers)
        i = 0
        j = length-1
        while(i < length-1):
            while(j >= 1):
                if numbers[i] + numbers[j] == target:
                    return[i+1, j+1]
                elif numbers[i] + numbers[j] > target:
                    j = j-1
                elif numbers[i] + numbers[j] < target:
                    i = i+1
    