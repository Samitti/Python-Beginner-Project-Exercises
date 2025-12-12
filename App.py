# even_numbers = 0
# for x in range(1, 10):
#     if x % 2 == 0:
#         print(f"{x} is even")
#         even_numbers += 1
# print(f"Total even numbers: {even_numbers}")

##################################

# import random
# while True:
#     user = input("Roll the dice? (y/n): ")
#     if user.lower() == 'n':
#         print("Maybe next time!")
#         exit()
#     if user.lower() == 'y':
#         dice_roll_first = random.randint(1, 6)
#         dice_roll_second = random.randint(1, 6)
#         print((dice_roll_first, dice_roll_second))
#     else:
#         print("Invalid input, please enter 'y' or 'n'.")


##################################

import random
number_to_guess = random.randint(1, 100)
while True:
    user_input = input("Guess the number between 1 and 100: ").strip().lower()
    if user_input == 'exit':
        print(f"The number was {number_to_guess}. Goodbye!")
        break
    elif not user_input.isdigit():
        print("Please enter a valid number or type 'exit' to quit.")
        continue
    elif int(user_input) < number_to_guess:
        print("Too low! Try again.")
    elif int(user_input) > number_to_guess:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed the number.")
        break
