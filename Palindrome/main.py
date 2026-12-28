 # Palindrome check: given a string, return True if it reads the same forwards and backwards, ignoring case and non-alphanumeric characters.

def palindrome(word):
    cleaned_word =''
    for i in word:
        if i.isalnum():
            cleaned_word+=i.lower()
    reversed_word =''
    for i in cleaned_word:
        reversed_word = i + reversed_word
    if cleaned_word == reversed_word:
        # return True
        print('True')
    else:
        # return False
        print('False')

if __name__ == '__main__':
    name = input('Enter a word/sentence which you want to check if it is Palindrome or not: ').lower()
    palindrome(name)