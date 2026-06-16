class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        stack = []
        remove = set()

        for i, ch in enumerate(s):
            if ch.isalpha():
                continue
            if ch == '(':
                stack.append(i)
            elif ch == ')':
                if stack:
                    stack.pop()
                else:
                    remove.add(i)

        remove.update(stack)

        result = []
        for i, ch in enumerate(s):
            if i not in remove:
                result.append(ch)

        return ''.join(result)


# s = "lee(t(c)o)de)"
# → "lee(t(c)o)de"
