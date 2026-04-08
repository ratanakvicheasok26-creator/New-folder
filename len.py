word = "python is easy to learn and has a large community of developers"
count  = len(word.split())



for i in range(len(word)):
    print(f"{i+1}th word is {word[i]}")