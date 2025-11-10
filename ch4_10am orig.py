

# Ask the player to choose a path
# Define the individual choices
# If the choice is left, the player finds a chest and if they open it they find a sword, if they choose not to they continue through the forest
# If the choice is right, the player continues through the forest.
# The player comes across a village and is given the option to sleep or to not sleep, if the player sleeps give them dialogue saying they decided to sleep in the village, otherwise the player continues their adventure


print ("Choose a path, left or right?")
choice = str (input())
left = 'left'
open = 'yes'
right = 'right'
accept = 'accept'
decline = 'decline'
if choice == left:
    choice2 = str (input("You found a chest! Open the chest? "))
    if choice2 == open:
        input("You found a sword! (Press any key to continue) ")
    else:
        input("You proceed through the forest without problem. (Press any key to continue)")

if choice == right:
    choice3 = str (input("You proceed through the forest without problems. (Press any key to continue)"))

choicevillage = str (input("You come across a village and you are offered a room, accept or decline? "))
if choicevillage == accept:
    print ("You decided to take a restftul sleep in the village.")
else:
    print ("You decided to continue adventuring through the night.")