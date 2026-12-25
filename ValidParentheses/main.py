# Valid parentheses: given a string of ()[]{} , determine if brackets are balanced and correctly nested.

def is_valid(s):
    stack = []
    mapping = {")": "(", "}": "{", "]": "["}

    for char in s:
        if char in mapping.values():
            stack.append(char)
        elif char in mapping.keys():
            if not stack or stack[-1] != mapping[char]:
                return False
            stack.pop()
    return not stack      
            
if __name__ == "__main__":
    parentheses_checker = '([{}])'
    print(is_valid(parentheses_checker))