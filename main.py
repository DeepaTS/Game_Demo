import random

playing = True

while playing:

    print("==============================")
    print("Welcome to the Adventure Game!")
    print("==============================")

    hero_name = input("what is your hero's name? ")

    print("You see three weapons on the ground!")
    # Sword attack 15-18, axe attack 10-20, bow attack 15
    print("1. Sword")
    print("2. Axe")
    print("3. Bow")
    
    hero_weapon = input("Please choose a weapon: ")
    if hero_weapon == "1":
        weapon_name = "Sword"
    elif hero_weapon == "2":
        weapon_name = "Axe"
    else:
        weapon_name = "Bow"

    hero_health = 100
    hero_attack = 20

    enemy_health = 75
    enemy_weapon = "Club"
    enemy_attack = 20 # random.randint(13, 25)

    battle_round = 1

    print(f"\nName: {hero_name}")
    print(f"Health: {hero_health}")
    print(f"Weapon: {weapon_name} with an attack of {hero_attack}")

    print(f"Welcome {hero_name}!")

    print("\nYou wake up in a room. After looking around, yo can go LEFT or RIGHT")

    choice = input("There are two doors. Do you go LEFT or RIGHT? ")

    if choice.lower().strip() == "left":
        print(f"you chose {choice.strip()}")
        print(f"Way to go {hero_name}! found a room full of treasure!")
        print("YOU WIN!")
    else:
        print(f"you chose {choice.strip()}")
        print("A big ol goblin bad guy jumps out!")

        attack_run_choice = input("\nwould you like to ATTACK or RUN?")
        if attack_run_choice.lower().strip() == "attack":
            while hero_health > 0 and enemy_health > 0:
                print(f"\nRound {battle_round}:")

                input("\nPress ENTER to attack!")

                if hero_weapon == "Sword":
                    hero_attack = random.randint(15, 18)
                elif hero_weapon == "Axe":
                    hero_attack = random.randint(10, 20)
                else:
                    hero_attack = 15

                print(f"\n You use your {weapon_name} and dealt {hero_attack} damage to the goblin!")   
                # print(f"You use your weapon {weapon_name}")
                enemy_health -= hero_attack
                if enemy_health <= 0:
                    print("Yay, you conquered the goblin! ")
                    break
                print(f"\nGoblin's health: {enemy_health}/75")
                enemy_attack = random.randint(13, 25)
                print(f"The goblin attacked and dealt {enemy_attack} damage to you!")
                
                hero_health -= enemy_attack
                if hero_health <= 0:
                    print(f"{hero_name} You were defeated by the goblin!")
                    break
                print(f"{hero_name}'s health: {hero_health}/100") 
                battle_round += 1
                

                # continue_choice = input("\nDo you want to continue fighting? (yes/no) ")
                # if continue_choice.lower().strip() != "yes":
                #     break     
        else:
            print("You escaped!")

    play_again = input("play again? (yes/no) ")
    if play_again.lower().strip() != "yes":
        playing = False
        print(f"Good game {hero_name}.. Thanks for playing!")

    # We need to limit the options users can input
    # we need to check after each round if the user wants to keep attacking
    # we need to figure out what happens after we defeat the monster and continue on
    # How to play again.
