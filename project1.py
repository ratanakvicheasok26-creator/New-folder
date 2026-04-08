#====== My orginal coding ======
# Algorithm for typing speed test

"""
1.  Import random and time libraries [O] 
2.  Prepare a list of sample texts   [O] 
3.  Set score, mistakes, accuracy, wpm = 0 [O]    
4.  Pick a random sentence from the list   [O]  
5.  Display the sentence to the user   [O]   
6.  Tell user to "Press Enter to start" [O]
7.  Record start_time when user presses Enter    [O] 
8.  Let user type the sentence and record their input     [O]
9.  Record end_time when user presses Enter   [O]  
10. Calculate time taken  [O]   
11. Calculate WPM   [O]  
12. Compare user input with original text    [O]
13. Count correct characters and mistakes [O]
14. Calculate accuracy %      [O]
15. Update score if accuracy is 100%     
16. Display results (time, wpm, accuracy, mistakes, score)     
17. Ask user "Play again? (yes/no)"     
18. If yes → go back to step 4      
19. If no  → print goodbye and exit     


"""
import random
import time


# List of the text
texts_list = [
    "Python is a high-level, interpreted programming language that emphasizes code readability",
    "I love python.",
    "python is a great language for data science and machine learning.",
    "python is easy to learn and has a large community of developers.",
    "python is used for web development, scientific computing, and artificial intelligence.",
]

# Set the variable 
score = 0
mistake = 0 
accuracy = 0
wpm = 0

# Define the random choice from the list
text_word = random.choice(texts_list)



# Communication with user 
print("WELCOM TO TYPING TESTOR!")
print("=" * 50)
print("\nLet's learn typing with us!!!\n")

# Tell the user how to start typing
user_start = input("Click Enter to start type: ...")
print(f"\n{text_word}\n")
print("=" *50)

start_time = time.time()

user_typing = input()

end_time = time.time()
 

# Caculate time that user use for write
time_taken = (end_time - start_time)/60

# Caculate WPM
user_wpm = ((len(user_typing.split())/time_taken))

# Compare user input with the orignal word 
correct_word = sum(1 for a , b in zip(user_typing, text_word) if a==b)

# Count the corect character and mistake 
mistake = len(text_word) - correct_word

# Caculate the accuracy
accuracy = (correct_word/len(text_word))*100
print(f"\n{time_taken} min\n")
print(f"\n{user_wpm} WPM\n")
print(f"\nOrignal:{len(text_word)}\n")
print(f"\nYour correct word:{correct_word}\n")
print(f"\n{accuracy}%\n")

ask_user = input("You wanna Play again or not:")

if ask_user == "yes":
  # List of the text
    texts_list = [
        "Python is a high-level, interpreted programming language that emphasizes code readability",
        "I love python.",
        "python is a great language for data science and machine learning.",
        "python is easy to learn and has a large community of developers.",
        "python is used for web development, scientific computing, and artificial intelligence.",
    ]

    # Set the variable 
    score = 0
    mistake = 0 
    accuracy = 0
    wpm = 0

    # Define the random choice from the list
    text_word = random.choice(texts_list)



    # Communication with user 
    print("WELCOM TO TYPING TESTOR!")
    print("=" * 50)
    print("\nLet's learn typing with us!!!\n")

    # Tell the user how to start typing
    user_start = input("Click Enter to start type: ...")
    print(f"\n{text_word}\n")
    print("=" *50)

    start_time = time.time()

    user_typing = input()

    end_time = time.time()
 

    # Caculate time that user use for write
    time_taken = (end_time - start_time)/60

    # Caculate WPM
    user_wpm = ((len(user_typing.split())/time_taken))

    # Compare user input with the orignal word 
    correct_word = sum(1 for a , b in zip(user_typing, text_word) if a==b)

    # Count the corect character and mistake 
    mistake = len(text_word) - correct_word

    # Caculate the accuracy
    accuracy = (correct_word/len(text_word))*100
    print(f"\n{time_taken} min\n")
    print(f"\n{user_wpm} WPM\n")
    print(f"\nOrignal:{len(text_word)}\n")
    print(f"\nYour correct word:{correct_word}\n")
    print(f"\n{accuracy}%\n")

    ask_user = input("You wanna Play again or not:")

elif ask_user == "No":
    print("goodbye")

# ====== clean by cloud code ======
# Algorithm for typing speed test

"""
1.  Import random and time libraries [O] 
2.  Prepare a list of sample texts   [O] 
3.  Set score, mistakes, accuracy, wpm = 0 [O]    
4.  Pick a random sentence from the list   [O]  
5.  Display the sentence to the user   [O]   
6.  Tell user to "Press Enter to start" [O]
7.  Record start_time when user presses Enter    [O] 
8.  Let user type the sentence and record their input     [O]
9.  Record end_time when user presses Enter   [O]  
10. Calculate time taken  [O]   
11. Calculate WPM   [O]  
12. Compare user input with original text    [O]
13. Count correct characters and mistakes [O]
14. Calculate accuracy %      [O]
15. Update score if accuracy is 100%   [O]  
16. Display results (time, wpm, accuracy, mistakes, score)    [O] 
17. Ask user "Play again? (yes/no)"     [O]
18. If yes → go back to step 4    [O]  
19. If no  → print goodbye and exit   [O]  


"""
import random
import time
# List of the text
texts_list = [
    "Python is a high-level, interpreted programming language that emphasizes code readability",
    "I love python.",
    "Python is a great language for data science and machine learning.",
    "Python is easy to learn and has a large community of developers.",
    "Python is used for web development, scientific computing, and artificial intelligence.",
]


# Set the variable 
score    = 0
mistake  = 0
accuracy = 0
wpm      = 0

#   Function to calculate results  
def calculate(user_typing, text_word):
    time_taken    = (end_time - start_time) / 60
    user_wpm      = len(user_typing.split()) / time_taken
    correct_word  = sum(1 for a, b in zip(user_typing, text_word) if a == b)
    mistake       = len(text_word) - correct_word
    accuracy      = (correct_word / len(text_word)) * 100
    return time_taken, user_wpm, correct_word, mistake, accuracy

#   Function to display results  
def display(time_taken, user_wpm, correct_word, mistake, accuracy):
    print("\n" + "=" * 50)
    print(f"  ⏱️  Time     : {round(time_taken, 2)} min")
    print(f"  🚀 WPM      : {round(user_wpm)} words/min")
    print(f"  ✅ Correct  : {correct_word} chars")
    print(f"  ❌ Mistakes : {mistake}")
    print(f"  🎯 Accuracy : {round(accuracy, 2)}%")
    print("=" * 50)

#   Game loop  
print("WELCOME TO TYPING TESTER!")
print("=" * 50)
print("\nLet's learn typing with us!!!\n")

while True:

    # Pick random text
    text_word = random.choice(texts_list)

    # Tell user to start
    input("\nPress Enter to start...")
    print(f"\n{text_word}\n")
    print("=" * 50)

    # Start timer and get input
    start_time   = time.time()
    user_typing  = input()
    end_time     = time.time()

    # Calculate and display results
    time_taken, user_wpm, correct_word, mistake, accuracy = calculate(user_typing, text_word)
    display(time_taken, user_wpm, correct_word, mistake, accuracy)

    # Update score
    if accuracy == 100:
        score += 1
    print(f"  ⭐ Score    : {score}")

    # Play again
    ask_user = input("\nPlay again? (yes/no): ").lower()
    if ask_user == "yes":
        continue
    else:
        print("\n👋 Goodbye! Keep practicing!")
        break
    