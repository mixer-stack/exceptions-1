#1
"""
file = open("texxt.txt", "w+")
for i in range(1,4):
    text = input(f"vvedit {i} ryadok: ")
    file.write(f"{text}\n")
file.close()
#2

try:
    with open("data.txt", "r") as file_2:
        print("file exist")
        lines_2 = file_2.readlines()
        for i in range(1, len(lines_2), 2):
            print(f"{lines_2[i]}")
except FileNotFoundError:
    print("cant acces file")
#3
with open("data.txt", "r") as file_3:
    lines_3 = file_3.readlines()
with open("filtered.txt", "w") as file_3:
    for i in range(len(lines_3)):
        if "python" in lines_3[i].lower():
            print(lines_3[i].strip())
            file_3.write(lines_3[i])
#4
name_4 = input("vvedit nazvu failu: ")
with open(name_4, "r") as f:
    text = f.read()
cleaned_text = ''.join(ch for ch in text if not ch.isdigit())
with open("cleaned.txt", "w") as f:
    f.write(cleaned_text)
#5
import re
from collections import Counter
with open("log.txt", "r") as file_5:
    text = file_5.read().lower()
    words_5 = re.split(r"\s+",text)
counter = Counter(words_5)
top_10 = counter.most_common(10)
with open("word_stats.txt", "w") as new_file_5:
    for word, freq in top_10:
        new_file_5.write(f"{word}: {freq}\n")
"""
#6
with open("data.txt", "r") as f:
    lines = f.readlines()
reversed_lines = lines[::-1]
with open("reversed.txt", "w") as f:
    f.writelines(reversed_lines)