class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s

        return res            
        

    def decode(self, s: str) -> List[str]:
        start = 0
        og_list = []

        # start is start of a word/ string; end is end of the word/ string
        while (start < len(s)):
            end = start

            #extracting the length of the word/ string
            while (s[end] != '#'):
                end += 1
            length = int(s[start : end])

            #Now, after the hashtag, extract the word with the help of it's extracted length (which we found out earlier)
            end = end + 1
            word = s[end : end + length]           
            
            og_list.append(word)

            #Now, prepare the 'start' to extract next word in the upcoming iteration by correctly positioning it after the end of the currently extracted word
            start = end + length

        #return the output - list of strings
        return og_list




        
