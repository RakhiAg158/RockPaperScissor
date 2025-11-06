import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
a=input("What do you choose? Type 0 for paper, 1 for rock and 2 for scissors\n")
if a==0:
    print(paper)
elif a==1:
    print(rock)
else:
    print(scissors)
b=random.randint(0,2)
print("Computer chose:\n" +str(b))
a=int(a)
b=int(b)
if b==0:
    print(paper)
elif b==1:
    print(rock)
else:
    print(scissors)
if a==1 and b==2:
    print("You Win")
elif b>a:
    print("You lose")
else:
    print("You entered an invalid number")