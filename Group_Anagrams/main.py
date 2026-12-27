# Group anagrams: given a list of words, group the ones that are anagrams of each other
# Two words are called anagrams if:
# - They contain exactly the same letters.
# - Each letter appears the same number of times.
# - The order of the letters can be different.

def anagrams(words):
    storage = {}
    for i in words:
        sorted_word=tuple(sorted(i))
        if sorted_word in storage:
            storage[sorted_word].append(i)
        else:
            storage[sorted_word]=[i]
    result = list(storage.values())
    return result

words_list = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(anagrams(words_list))