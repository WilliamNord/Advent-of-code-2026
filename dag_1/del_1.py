num_count = {
    
}

with open("../input.txt", mode="r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        print(line)
        num_count[line] = num_count.get(line, 0) +1

sortert_liste = sorted(num_count.items(), key=lambda item: item[1], reverse=True)

multiplied = 1
for item in sortert_liste[0:3]:
    multiplied *= int(item[0])
    
print(multiplied)

