# Дана строка-предложение на русском языке. Преобразовать строку так, чтобы
# каждое слово начиналось с заглавной буквы. Слова, не начинающиеся с буквы,
# не изменять.
s = input("Введите предложение: ")
words = s.split(" ")
for i in range(len(words)):
    if words[i] != "" and words[i][0].isalpha():
        words[i] = words[i][0].upper() + words[i][1:]
result = " ".join(words)
print("Исходная строка:", s)
print("Результирующая строка:", result)
