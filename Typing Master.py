import random

words = ["watermelon", "peach", "pomegranate", "pear", 
         "orange", "kiwi", "grapes", "pineapple", 
         "banana", "apple", "strawberry", "blueberry",
         "raspberry", "blackberry", "lemon", "grapefruit",
         "mango", "papaya", "plum", "apricot",
         "coconut", "avocado", "canteloupe", "cherry"]


gamewords = random.sample(words, 10)

mistakes = 0
rightones = 0

print("Welcome to Typing Master! In this game you must correctly type the word shown as quickly as possible." \
" Let's begin... ready... set... TYPE!")
print("--------------------------------")
for words in gamewords:
    print(words)
    typing = input()
    if typing == words:
        print("Correct!:D")
        rightones += 1
    else:
        print(f"Wrong!:( Mistakes made: {mistakes}")
        mistakes += 1

finalscore = (rightones / (rightones + mistakes)) * 100
print (f"Congrats! You have an accuracy of: {finalscore}%")

