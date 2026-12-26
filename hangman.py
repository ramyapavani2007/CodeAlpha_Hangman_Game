import random
words = ["apple","banana","orange","grapes","papaya"]
word = random.choice(words)
display = ["-"] * len(word)
wrong_guesses = 0
max_attempts = 6
guessed_letters = []
print("welcome to hangman!")
print("guess the word:", " ".join(display))
while wrong_guesses<max_attempts and "-" in display:
    guess = input("guess a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("please enter only one letter!")
        continue
    if guess in guessed_letters:
        print("you already guessed that letter!")
        continue
    guessed_letters.append(guess)
    if guess in word:
        print("correct guess!")
        for index, letter in enumerate(word):
            if letter == guess:
                display[index] = guess
    else:
            print("wrong guess!")
            wrong_guesses = wrong_guesses + 1
    print("word:", " ".join(display))
    print("wrong_attempts:", wrong_guesses)
if "-" not in display:
        print("congratulations! you won!")
else:
        print("game over!")
        print("the correct word was:", word)
        print("better luck next time!")




