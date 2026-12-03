print("2)")
text = "Текст это зафиксированная на каком-либо материальном носителе человеческая мысль. В общем плане связная и полная последовательность символов. Существуют две основные трактовки понятия «текст»: имманентная и репрезентативная. Имманентный подход подразумевает отношение к тексту как к автономной реальности, нацеленность на выявление его внутренней структуры. Репрезентативный же подразумевает рассмотрение текста как особой формы представления информации о внешней тексту действительности."
print(text)

print("3)")
sentences = text.split(". ")
print(sentences[0])

print("4)")
sentences2 = sentences[::-1]
print("ДО")
print(sentences)
print("ПОСЛЕ")
print(sentences2)

print("5)")
words = text.split(" ")
arr = []

for i in range(len(words)):
    a = words[i]
    c = 1
    aa = 1

    for ar in arr:
        if ar == a:
            aa += 1
    if aa > 1:
        break

    for j in range(len(words)):
        b = words[j]
        if a == b and i != j:
            c += 1

    if c > 1:
        print(a + ": " + str(c))
        arr.append(a)


print("6)")
atext = text.replace("а", "о")
aAtext = text.replace("А", "О")
print(aAtext)
