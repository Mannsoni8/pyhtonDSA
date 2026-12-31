a = 121
b = a
rev = 0
while(b>0):
    dig = b%10
    rev = rev*10 + dig
    b = b//10
if a == rev:
    print("The number is palindrome") 
else :
    print("The number is not palindrome")       