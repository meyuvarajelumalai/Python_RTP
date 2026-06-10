# word = "DEVELOPER"
# reversed = word[::-1]
# print(reversed)

word = "I AM A PROGRAMMER"
occurrence = {}
for ch in word:
    occurrence[ch]= occurrence.get(ch,0) +1
print(occurrence)