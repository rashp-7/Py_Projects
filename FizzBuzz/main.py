#FizzBuzz: for numbers 1 to n, print "Fizz" for multiples of 3, "Buzz" for multiples of 5,and "FizzBuzz" for both.

def fizzbuzz(n):
   for i in range(1,n+1):
       if i%3==0 and i%5==0:
           print('FizzBuzz')
       elif i%5==0:
           print('Buzz')
       elif i%3==0:
           print('Fizz')
       else:
           print(i)


number = int(input('Enter the number of your wish: '))
fizzbuzz(number)