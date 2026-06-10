# String Occurance

s = "hello World"
sub = "hello"
count = s.count(sub)
print(count)
# Character Count
s = "Interview"
char_count={}
for ch in s:
    char_count[ch]=char_count.get(ch,0)+1
print(char_count)
    
s = "python is easy and python is powerfull"
words = s.split()
word_count={}
for word in words:
    word_count[word]=word_count.get(word,0)+1    
print(word_count)

s = "python"
print(s[::-1])

s = "Python"
rev = ""
for ch in s:
    rev = ch + rev
print(rev)


nums=[1, 2, 3, 4, 4, 5]
unique_nums = list(set(nums))
print(unique_nums)

s = "Yuvaraj"
if s == s[::-1]:
    print("Palindrome")
else:    
    print("Not a Palindrome")


num = 122
original_num = num
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10
    
if original_num == rev:
    print("Palindrome")
else:
    print("Not a Palindrome")