#Reverse a string without using [::-1] or reversed().
def reverse_string(word):
    reversed_word=''
    for i in word:
        reversed_word=i+reversed_word
    return reversed_word

if __name__ == "__main__":
    user_input = input("Enter the word which you would like to reverse: ").lower()
    result_1 = reverse_string(user_input)
    print(f"Reverse of the string {user_input} is : {result_1}")

#Reverse a string using [::-1]
user_input = input("Enter the word which you would like to reverse: ").lower()
result_2 = user_input[::-1]
print(f"Reverse of the string {user_input} is : {result_2}")

#Reverse a string using reversed().
user_input = input("Enter the word which you would like to reverse: ").lower()
result_3 = ''.join(reversed(user_input))
print(f"Reverse of the string {user_input} is : {result_3}")


