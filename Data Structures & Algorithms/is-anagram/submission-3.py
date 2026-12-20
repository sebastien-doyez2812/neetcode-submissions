class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        # s_sorted = "".join(sorted(s))
        # t_sorted = "".join(sorted(t))
        
        # return s_sorted == t_sorted

        s_dict = {}
        t_dict = {}
        for idx in range(len(s)):
            if s[idx] not in s_dict:
                s_dict[s[idx]]= 1
            else:
                s_dict[s[idx]] += 1

            if t[idx] not in t_dict:
                t_dict[t[idx]]= 1
            else:
                t_dict[t[idx]] += 1
    
        for key, value in s_dict.items():
            if key not in t_dict:
                return False
            elif value != t_dict[key]:
                return False
        return True