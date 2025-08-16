def rem(l, word):
    n = []
    for item in l:
        if not (item == word):
            n.append(item.strip(word))
    return n

l = ["Vishal","vinay","yash","anand"]

print(rem(l,"anand"))

#     ['Vishal', 'vinay', 'yash']