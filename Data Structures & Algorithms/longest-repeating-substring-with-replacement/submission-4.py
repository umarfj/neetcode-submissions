class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0 
        maxlen = 0
        hashmap = {}
        for right_index,right_number in enumerate(s):
            hashmap[right_number] = hashmap.get(right_number,0) + 1
            is_valid = ((right_index - left + 1) - max(hashmap.values())) <= k
                
            if is_valid:
                maxlen = max(maxlen,right_index-left+1)
            else:
                while (right_index - left + 1) - max(hashmap.values()) > k:
                    hashmap[s[left]] -=1
                    left +=1
            
        return maxlen


        

            