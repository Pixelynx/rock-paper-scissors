
# Rock
rock = str("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")

# Paper
paper = str("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")

# Scissors
scissors = ("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")

# ask user for their choice
# store user's chouce
# computer choice
# store options in List
# use random.choice and store computer choice
# compare choices
# if same choices, tie
# if rock + paper, paper wins
# if rock + scissors, rock wins
# if paper + scissors, scissors wins

options = [rock, paper, scissors]

def invalid_option():
    print("Please pick an approved option.")

print("*==========================================================================*")
print("Welcome to our Rock Paper Scissors Game!")
print("Can you beat the computer?")
print("*==========================================================================*")
user_choice = input("Pick Rock, Paper or Scissors: ").lower()


print(user_choice)