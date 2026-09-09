b=(input('enter character:'))
if  b=='a' or b=='e' or b=='i' or b=='o' or b=='u':
    print('vowel')
else:
    print('consonant')
#or
vowel= ('a', 'e', 'i', 'o', 'u')
digit=('1', '2', '3','4','5','6','7','8','9','0')
n=(input('enter character:'))
if n in vowel:
    print('ok')
if n in digit:
    print('digit')


