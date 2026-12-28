# Choose Your Own Adventure: Surving a Zombie Apocalypse 
def chapter_1():
    choice_1 = int(input("After waking up will you wak out of the hospital room (1) or look outside of your window? (2)"))
    if choice_1 == 1:
        print("\nYou have encountered a zombie!")
        choice1_1 = int(input("\nDo you grab the nearest weapon (1) or Punch Zombie(2) "))
        if choice1_1 == 1:
            print("\nYou picked up a rusty pole and hits the zombie leading you outside of the hospital safely!")
        else:
            print("\nYou punching the zombie led it to eating your hand, leaving you to turn into a zombie")
        
    elif choice_1 == 2:
        print ("\nThe outside of your window is a brick wall.")
        choice1_2 = int(input("\nDo you walk outside of the room quietly (1) or Break window inside the hospital room (2)"))
        if choice1_2 == 1:
            print("\nYou safely got outside of the hospital without encountering a zombie")
        else:
            print("\nBreaking the window caused to much noise, attracting the zombies which end up getting to you before the glass breaks. You died!")
 
def chapter_2():   
    choice_2 = int(input("\nAfter escaping the hospital will you leave the city - yes (1) or no (2)? "))
    if choice_2 == 1:
        print("\nYou have found other surviving humans, and have formed a group to help fight zombies and look for the cure.")
    else: 
        print("\nYou end up getting attack by zombies after surviving on your own for a while. With no one to help you end up turning into a zombie.")
        
def chapter_3():
    choice_3 = int(input("\nNow that you have found a group you guys begin searching for the cure! You find out that one of the cure samples are in neighboring city with the most zombies - do you go to neiboring city (1) or keep searching other cities (2)? "))
    if choice_3 == 1:
        choice3_1 = int(input("\nYour group fights off a lot of zombies leaving yourself injured by one of the zombies, but you find one cure sample. You can either save yourself (1) or save humanity (2) ?"))
        if choice3_1 ==1:
            print("\nYou survived! However, you are the only human left in your group due to them getting injured from zombies.")
        else:
            print("\nYou Die! However, humanity is restored with your name being honored for your sacrifice!")
    else: 
        print("\nYour group travels far to another city, yall find multiple cure samples saving yourself and humanity! ")
    
    print("The End!")
        
print("Welcome to Choose Your Own Adventure:Surviving a Zombie Apocalypse!\n")
print("You have woken up from a three month coma, to find out the world you know is now taken over by zombies!It is now your job to survive and find the cure that can save yourself and the rest of humanity!\n")
print("Guide:")
print("1. Pick the best choice \n 2. All choices will require you to choose either (1) or (2)\n 3. All Choices have consequences \n 4. Have Fun and Good Luck! ")
print("-----------------------------------------------------")

    
chapter_1()
chapter_2()
chapter_3()



    
