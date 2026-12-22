# Count character frequency: given a string, return a dict of each character's count (try it with and without collections.Counter ).
def CountCharacters(word):
    output = {}
    for i in word:
        if i in output:
            output[i] += 1
        else:
            output[i] = 1
    return output


if __name__ == "__main__":
    user_input = input("Enter a string: ").lower()
    result = CountCharacters(user_input)
    print(result)
