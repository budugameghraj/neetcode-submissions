class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        check={}
        for i in range(len(strs)):
            x="".join(sorted(strs[i]))
            if x in check:
                check[x].append(strs[i])
            else:
                check[x]=[strs[i]]
        return list(check.values())