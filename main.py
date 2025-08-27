import random
import sys, time

gryffindor = 0
ravenclaw = 0
hufflepuff = 0
slytherin = 0

print("Welcome to Hogwarts!")
time.sleep(3)

houses = {
    "Gryffindor" : "Bravery, Courage, Confidence, Chivalry, Daring",
    "Ravenclaw" : "Intelligence, Creativity, Wisdom, Individuality, Curiosity",
    "Hufflepuff" : "Loyalty, Patience, Kindness, Fairness, Hard Work",
    "Slytherin" : "Ambition, Cunning, Resourcefulness, Determination, Leadership"
}

Q1 = str(input("What best fits your character? [1] Bravery / [2] Intelligence / [3] Loyalty / [4] Ambition : "))
if Q1 == "1":
    gryffindor = gryffindor + 1
elif Q1 == "2":
    ravenclaw = ravenclaw + 1
elif Q1 == "3":
    hufflepuff = hufflepuff + 1
elif Q1 == "4":
    slytherin = slytherin + 1
else:
    print("Choice Invalid, Restarting...")
    time.sleep(5)
    sys.exit()

Q2 = str(input("What best fits your character? [1] Courage / [2] Creativity / [3] Patience / [4] Cunning : "))
if Q2 == "1":
    gryffindor = gryffindor + 1
elif Q2 == "2":
    ravenclaw = ravenclaw + 1
elif Q2 == "3":
    hufflepuff = hufflepuff + 1
elif Q2 == "4":
    slytherin = slytherin + 1
else:
    print("Choice Invalid, Restarting...")
    time.sleep(5)
    sys.exit()

Q3 = str(input("What best fits your character? [1] Confidence / [2] Wisdom / [3] Kindness / [4] Resourcefulness : "))
if Q3 == "1":
    gryffindor = gryffindor + 1
elif Q3 == "2":
    ravenclaw = ravenclaw + 1
elif Q3 == "3":
    hufflepuff = hufflepuff + 1
elif Q3 == "4":
    slytherin = slytherin + 1
else:
    print("Choice Invalid, Restarting...")
    time.sleep(5)
    sys.exit()

Q4 = str(input("What best fits your character? [1] Chivalry / [2] Individuality / [3] Fairness / [4] Determination : "))
if Q4 == "1":
    gryffindor = gryffindor + 1
elif Q4 == "2":
    ravenclaw = ravenclaw + 1
elif Q4 == "3":
    hufflepuff = hufflepuff + 1
elif Q4 == "4":
    slytherin = slytherin + 1
else:
    print("Choice Invalid, Restarting...")
    time.sleep(5)
    sys.exit()

Q5 = str(input("What best fits your character? [1] Daring / [2] Curiosity / [3] Hard Work / [4] Leadership : "))
if Q5 == "1":
    gryffindor = gryffindor + 1
elif Q5 == "2":
    ravenclaw = ravenclaw + 1
elif Q5 == "3":
    hufflepuff = hufflepuff + 1
elif Q5 == "4":
    slytherin = slytherin + 1
else:
    print("Choice Invalid, Restarting...")
    time.sleep(5)
    sys.exit()

# Analyzing Info / Deciding House

sorting_hat_lines = [
    "You hide more beneath the surface than most would ever guess.",
    "I see choices weighing heavily on you, but only one path is clear to me.",
    "Your future sings loudly in my ears, though you cannot yet hear the tune.",
    "Strange… you’re not as simple to place as you appear.",
    "I glimpse shadows of greatness, though from where it shall rise, I alone know.",
    "You carry secrets even you have not discovered yet.",
    "There is potential in you, raw and untamed, waiting to be shaped.",
    "The threads of fate tug strongly, and I must decide where to knot them.",
    "You would thrive in many places, but only one truly belongs to you.",
    "Yes… yes, I know exactly where you are meant to be."
]

rand = random.randint(1, 10)

if gryffindor > max(ravenclaw, hufflepuff, slytherin):
    print(sorting_hat_lines[rand - 1])
    time.sleep(3)
    print("Gryffindor!")

elif ravenclaw > max(slytherin, gryffindor, hufflepuff):
    print(sorting_hat_lines[rand - 1])
    time.sleep(3)
    print("Ravenclaw!")

elif hufflepuff > max(slytherin, gryffindor, ravenclaw):
    print(sorting_hat_lines[rand - 1])
    time.sleep(3)
    print("Hufflepuff!")

elif slytherin > max(gryffindor, ravenclaw, hufflepuff):
    print(sorting_hat_lines[rand - 1])
    time.sleep(3)
    print("Slytherin!")

else:
    print("Wait... You are something else...")
    time.sleep(2)
    print("Something that shouldn't belong in Hogwarts...")