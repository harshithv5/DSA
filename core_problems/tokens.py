from typing import List
import string

class Solution:
    def tokenize(self, text: str) -> List[str]:

        result = []
        curr_token = []

        def flush():
            if curr_token:
                result.append(''.join(curr_token))
                curr_token.clear()

        for ch in text:

            if ch.isalnum() or ch in ("'", "-"):
                curr_token.append(ch)

            elif ch.isspace():
                flush()

            elif ch in string.punctuation:
                flush()
                result.append(ch)

        flush()

        return result
                         
    
if __name__ == "__main__":
    text = "Hello, I'm Harshith!"
    solution = Solution()

    output = solution.tokenize(text)

    print(output)
    