class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            # Prefix each string with its length and a delimiter '#'
            res.append(f"{len(s)}#{s}")
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        
        while i < len(s):
            # Find the delimiter '#' to extract the length of the next string
            j = i
            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            
            # Extract the exact number of characters after '#'
            start = j + 1
            end = start + length
            res.append(s[start:end])
            
            # Move pointer to the start of the next encoded block
            i = end
            
        return res
