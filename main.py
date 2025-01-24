import random
import info

print(info.textProba)

def moanty_hall_strateg(num_itterations, chouse):
    countFalse = 0
    countTrue = 0
    a = 0

    while a != num_itterations:
        doorTrue = random.randint(1, 3)
        doorChouse = random.randint(1, 3)
        doorOut = [1, 2, 3]

        if doorTrue != doorChouse:
            doorOut.remove(doorTrue)
            doorOut.remove(doorChouse)
        else:
            doorOut.remove(doorTrue)

        doorOut = doorOut[0]

        allDoors = [1, 2, 3]
        allDoors.remove(doorOut)

        if chouse == 1: #TODO выбор
            allDoors.remove(doorChouse)
            doorChouse = allDoors[0]


        if doorChouse == doorTrue:
            countTrue += 1
        else:
            countFalse += 1

        a += 1

    return f"True: {countTrue}, False: {countFalse}, Win: {countTrue / num_itterations * 100}%"


chouse = int(input("""
in favor: 1
against: 2
"""))
num_itterations = int(input("Enter the number of iterations (>10 000 000 please): "))

if chouse == 1 or chouse == 2:
    print(moanty_hall_strateg(num_itterations, chouse))
else:
    print("only 1 or 2, one more")



