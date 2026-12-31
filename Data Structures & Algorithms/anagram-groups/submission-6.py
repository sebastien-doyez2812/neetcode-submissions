# class Solution:
#     def groupAnagrams(self, strs: List[str]):
#         anagrams = []
#         dict_words = {}
        
#         for word in strs:
#             if len(word) not in dict_words.keys():
#                 dict_words[len(word)] = [word]
#             else:    
#                 dict_words[len(word)].append(word)

#         def isAnagram(word1, word2):
#             # tab_1 = [caracter for caracter in word1]
#             # tab_2 = [caracter for caracter in word2]
#             for caracter1 in tab_1:
#                 if caracter1 not in tab_2:
#                     return False
#                 tab_2.remove(caracter1)
#             return True
        
#         for group in dict_words.values():
#             while(len(group) > 0):
#                 current_word = group.pop(0)
#                 anagram_group = [current_word]
#                 remaining = []
#                 for word2 in group:
#                     if isAnagram(current_word, word2):
#                         anagram_group.append(word2)
#                     else:
#                         remaining.append(word2)
#                 group = remaining
#                 anagrams.append(anagram_group)
#         return anagrams

from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for word in strs:
            key = "".join(sorted(word))
            groups[key].append(word)
        return list(groups.values())