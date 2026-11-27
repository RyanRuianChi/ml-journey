import re
input_txt = input("The sentence to process: ")
input_word = input_txt.split()
cap_txt = [word.lower() for word in input_word]
final_txt = []
for text in cap_txt:
    clean = [w for w in re.split(r'[,.!:?\s]+', text) if w]
    final_txt.extend(clean)
unique = []
index = []
is_unique = True
freq = []
for n in range(len(final_txt)):
    temp = final_txt[n]
    count = -1
    for i in range(n):
        count += 1
        if final_txt[i] == temp:
            is_unique = False
            break
    if is_unique:
        unique.append(temp)
        freq.append(1)
        index.append(n)
    else:
        for k in range(len(index)):
            if count == index[k]:
                freq[k] += 1
                break
    is_unique = True
    count = -1
for j in range(len(unique)):
    print(str(unique[j])+":"+ str(freq[j]))
