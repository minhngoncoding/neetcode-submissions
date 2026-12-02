class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = []
        for string in strs:
            encoded_string.append(str(len(string)) + "#" + string)

        return "".join(encoded_string)

    def decode(self, s: str) -> List[str]:
        decode_result = []
        
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1

            string_length = int(s[i:j])

            string_start  = j + 1
            string_end    = string_start + string_length

            decode_result.append(s[string_start: string_end])
            
            i = string_end

        return decode_result