import time
start = time.perf_counter()

with open('C:/Users/DeLL/Documents/Project euler/words.txt', 'r', encoding='utf-8') as file:
    text = file.read()
    
words = text.strip('"').split('","')
maxlen = max(len(x) for x in words)
value = {'A':1, 'B':2, 'C':3, 'D':4, 'E':5, 'F':6, 'G':7, 'H':8, 'I':9, 'J':10,
         'K':11, 'L':12, 'M':13, 'N':14, 'O':15, 'P':16, 'Q':17, 'R':18, 'S':19,
         'T':20, 'U':21, 'V':22, 'W':23, 'X':24, 'Y':25, 'Z':26}

# Generating triangular numbers
i = 1
triangulars = []
while True:
    num = i*(i+1)/2
    if num > 26*maxlen:
        break
    triangulars.append(num)
    i += 1

count = 0
for word in words:
    wordValue = sum(value[x] for x in word)
    if wordValue in triangulars:
        count += 1
    

print(count)

stop = time.perf_counter()

print('Elapsed time:', stop-start)
    


    



