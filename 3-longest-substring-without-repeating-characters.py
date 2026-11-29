# store each val in hashmap, each time we increment and find new value, 
# store char and pos in map and continue.
# if we find duplicate, (2 identical chars at j and i<j), update pos to new pos
# finally we need to remove all entries with val < d1[s[j]]
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) < 2:
            return len(s)
        d1 = {s[0]: 0}
        i,j,best=0,1,1
        while j<len(s):
            if s[j] in d1: 
                if len(d1) > best: 
                    best = len(d1) 
                threshold = d1[s[j]]
                d1 = {key: value for key, value in d1.items() if value >= threshold}
                i+=1
            d1[s[j]]=j
            j+=1
        return max(len(d1),best)
    
if __name__ == "__main__":
    print(Solution().lengthOfLongestSubstring("abcabcbb"))
    print(Solution().lengthOfLongestSubstring("bbbbb"))
    print(Solution().lengthOfLongestSubstring("pwwkew"))
    print(Solution().lengthOfLongestSubstring("mq"))
    print(Solution().lengthOfLongestSubstring("eea"))
    print(Solution().lengthOfLongestSubstring("adcd"))