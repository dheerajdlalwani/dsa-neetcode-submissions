class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        length = len(strs)
        sorted_strs = dict()
        for i in range(length):
            if not sorted_strs.get("".join(sorted(strs[i]))):
                sorted_strs["".join(sorted(strs[i]))] = [strs[i]]
            else:
                sorted_strs["".join(sorted(strs[i]))].append(strs[i])
        
        return list(sorted_strs.values())
            
        
