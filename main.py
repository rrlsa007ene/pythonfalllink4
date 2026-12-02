import random
class Pilot:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.max_health = 100
        self.xp = 0
        self.level = 1
        self.weapon_damage = 25
        self.weapon_level = 0
        self.armor_level = 0

def update_level(player):
    if player.xp >= 350:
        player.level = 3
    elif player.xp >= 50:
        player.level = 2
    else:
        player.level = 1

def combat(player, enemy, enemy_health, damage_range):
    turn = 0
    phase_two = False
    print("\n" + enemy, "has entered the arena!")

    while enemy_health > 0 and player.health > 0:
        print("\nENEMY:", enemy)
        print("ENEMY HP:", max(0,enemy_health))
        print("YOUR HP:", max(0,player.health))
        print("\n1. ATTACK")
        print("2. DEFEND")
        print("3. RETREAT")
        print("4. RETURN TO MENU")
        action = input("\nEnter your action: ")

        if action == "1":
            player_dmg = random.randint(max(1, player.weapon_damage - 10), player.weapon_damage + 10)

            critical_chance = random.randint(1, 100)
            if critical_chance <= 40:
                player_dmg *= 2
                print("CRITICAL HIT!")
            enemy_health -= player_dmg
            print("YOU ATTACKED", enemy)
            print("DMG DEALT:", player_dmg)

            if enemy_health > 0:
                enemy_damage = random.randint(damage_range[0], damage_range[1])
                enemy_damage = max(0, enemy_damage - (player.armor_level*5))
                player.health -= enemy_damage
                print(enemy, "attacked back!")
                print("DMG RECEIVED:", enemy_damage)

        elif action == "2":
            old_health = player.health
            player.health = min(player.health + 10, player.max_health)
            healed = player.health - old_health
            print("You defended yourself!")
            print("HEALED:", healed, "HP")
            damage_chance = random.randint(1, 100)
            if enemy == "Ash":
                pierce_chance = 60
            elif enemy == "Viper":
                pierce_chance = 45
            else:
                pierce_chance = 30

            if damage_chance <= pierce_chance:
                enemy_damage = random.randint(damage_range[0], damage_range[1])
                enemy_damage = max(0, enemy_damage - (player.armor_level * 5))

                if enemy == "Ash":
                    print("ASH used PHASE TEAR!")
                    print("Her sword bypassed your shield!")
                else:
                    enemy_damage //= 2
                    print("The enemy cracked your shield!\nYou blocked half the damage.")

                player.health -= enemy_damage
                print("DMG RECEIVED:", enemy_damage)

            else:
                print("YOUR SHIELD BLOCKED THE ATTACK!")

        elif action == "3":
            retreat_chance = random.randint(1, 100)
            if retreat_chance <= 50:
                print("\nYou retreated from combat!")
                print("You avoided the enemy's attack.")
                continue
            else:
                print(enemy, "caught you off guard!")
                enemy_damage = random.randint(damage_range[0], damage_range[1])
                enemy_damage = max(0, enemy_damage - (player.armor_level * 5))
                player.health -= enemy_damage
                print("You got attacked while retreating!")
                print("DMG RECEIVED:", enemy_damage)

        elif action == "4":
            while True:
                print("\n- MENU -")
                print("1. Statistics")
                print("2. How to Play")
                print("3. Resume Mission")

                menu_choice = input("\nEnter your choice: ")

                if menu_choice == "1":
                    print("\nYOUR STATISTICS:")
                    print("PILOT:", player.name)
                    print("HEALTH:", player.health)
                    print("XP:", player.xp)
                    print("LEVEL:", player.level)
                    print("WEAPON DAMAGE:", player.weapon_damage)
                    print("ARMOR LEVEL:", player.armor_level)

                elif menu_choice == "2":
                    print("\n- MISSION HELP -")
                    print("1. Attacking: deal a randomly generated number of damage.\nEnemies will strike back if you choose this option.")
                    print("2. Defend: reduce incoming damage and heal 10HP. Enemies have a chance to pierce your shield!")
                    print("3. Retreat: skips the player's/enemies's turn. Enemies have a chance to catch you off guard!")

                elif menu_choice == "3":
                    print("\n Returning to combat...")
                    break

                else:
                    print("Please choose a valid option.")

            continue

        else:
            print("Invalid action. Try again!")
            continue
        #enemy 3 reaper heavy attack new
        turn+=1
        if (enemy == "Reaper" and 0 < enemy_health and turn > 0 and player.health > 0 and turn % 3 == 0):
            print("\n Reaper is charging a HEAVY ATTACK!")
            heavy_attack = random.randint(30, 40)
            player.health -= heavy_attack
            print("HEAVY DMG RECEIVED:", heavy_attack)
            print("YOUR HP:", player.health)


        if enemy == "Viper" and 0 < enemy_health <= 100 and not phase_two and player.health > 0:
            phase_two = True
            damage_range = (30,50)
            print("Viper charged his ULTIMATE!\nINCOMING MISSILE BARRAGE")


            total_damage = 0
            for missile in range(5):
                missile_damage = random.randint(10, 20)
                missile_damage = max(0, missile_damage - (player.armor_level*5))

                player.health -= missile_damage
                total_damage += missile_damage
                print("MISSILE", missile + 1, "HIT")
                print("DMG RECEIVED:", missile_damage)

                if player.health <= 0:
                    break

            print("\nTOTAL MISSILE DAMAGE:", total_damage)
            print("YOUR HP:", max(0, player.health))

    if player.health <= 0:
        print("\n", player.name, "is down!")
        print("GAME OVER")
        return False

    print("\nENEMY DEFEATED!")
    print("VICTORY!")
    player.health = player.max_health
    print("Your health has been fully restored.")
    return True

def shop(player):
    shop_choice = input("\nEnter the upgrade shop? (y/n): ").lower()

    if shop_choice == "n":
        print("Leaving shop ...")
        return

    if shop_choice == "y":
        print("\nWelcome to the upgrade shop!")
        print("You can only purchase 1 upgrade per visit.")

    while True:
        print("1. Upgrade weapon")
        print("2. Upgrade gear")
        print("3. Exit shop")

        upgrade = input("Choose an upgrade: ")

        if upgrade == "1":
            player.weapon_damage += 15
            player.weapon_level += 1
            print("Weapon damage increased by 15 points.")
            return
        elif upgrade == "2":
            player.armor_level += 1
            print("Your armor now reduces more damage.")
            return
        elif upgrade == "3":
            print("Exiting shop...")
            return
        else:
            print("Please choose a valid choice.")
            continue


def upgrade_hint(next_enemy):
    print("\nA fellow PILOT leans in to tell you something...")

    if next_enemy == "Ash":
        print("PILOT: 'I heard the next enemy has an ability to pass through shields with her PHASE TEAR...'")
        print("HINT: Ash has a 60% chance to pierce through your armor, but is weaker than other enemies. Armor still reduces her damage.\nChoose an upgrade that increases your survival.")

    elif next_enemy == "Reaper":
        print("PILOT: 'I heard the next enemy is really strong... I didn't stand a chance!'")
        print("HINT: Reaper uses a powerful HEAVY ATTACK every third turn. Choose an upgrade that increases your survival.")

    elif next_enemy == "Viper":
        print("PILOT: 'You're fighting THAT guy next? Did you hear about his MISSILE BARRAGE?'")
        print("HINT: Viper launches 5 missiles when his HP drops to 100. Armor reduces the damage of each missile.")

#menu and beginning
choice = "1"
player = Pilot("Unknown")

accuracy = 75
missions_complete = 0
difficulty = "Not selected"
while choice != "4":
    print("\nWelcome to PYTHONFALL.")
    print("\n1. START")
    print("2. STATISTICS")
    print("3. HELP/HOW TO PLAY")
    print("4. QUIT")
    choice = input("\nEnter your choice (as a number): ")
    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice!")
        continue

    #game start
    if choice == "1":
        pilot_name = input("Enter Your Pilot Name: ")
        player = Pilot(pilot_name)
        missions_complete = 0
        accuracy = 75
        print("\nWelcome,", player.name)
        print("\nSelect Difficulty.")
        print("1. EASY")
        print("2. MEDIUM")
        print("3. HARD")

        while True:
            difficulty_choice = input("Enter difficulty: ").lower()

            if difficulty_choice in ["1", "easy"]:
                difficulty = "EASY MODE"
                break
            elif difficulty_choice in ["2", "medium"]:
                difficulty = "MEDIUM MODE"
                break
            elif difficulty_choice in ["3", "hard"]:
                difficulty = "HARD MODE"
                break
            else:
                print("Invalid difficulty!")

        print("\nPILOT:", player.name)
        print("DIFFICULTY:", difficulty)
        print("\nTraining simulation starting...")
        print("Welcome to your first training mission, Pilot!")
        print("\nHEALTH:", player.health)
        print("XP:", player.xp)
        print("LEVEL:", player.level)
        print("ACCURACY:", accuracy, "%")
        print("\n| MISSION 1 - TARGET PRACTICE |")

        ready = input("\nReady to begin, Pilot? Y/N: ")
        if ready.lower() == "n":
            print("Mission cancelled.")
            continue
        elif ready.lower() != "y":
            print("Invalid response. Returning you to main menu.")
            continue

        print("Training beginning...")
        print("\nYour objective is to hit at least 3 targets.")
        print("There are 10 total targets.")
        while True:
            try:
                hit = int(input("\nHow many targets did you hit? "))
                if 0 <= hit <= 10:
                    break
                else:
                    print("Enter a number between 0 and 10.")
            except ValueError:
                print("Please enter a valid number.")

        if hit >= 8:
            player.xp = 200
        elif hit >= 3:
            player.xp = 100
        elif hit == 2:
            player.xp = 50
        else:
            player.xp = 0

        print("XP points earned:", player.xp)
        update_level(player)
        targets_total = 10
        accuracy = (hit / targets_total) * 100
        print("MISSION ACCURACY:", accuracy, "%")

        if accuracy >= 90:
            rank = "S RANK"
        elif accuracy >= 70:
            rank = "A RANK"
        elif accuracy >= 60:
            rank = "B RANK"
        elif accuracy >= 50:
            rank = "C RANK"
        else:
            rank = "D RANK"

        missions_complete += 1

        print("MISSION 1 COMPLETE")
        print("\nPilot:", player.name)
        print("Targets Hit:", hit, "/ 10")
        print("Accuracy:", accuracy, "%")
        print("XP Earned:", player.xp)
        print("Current Level:", player.level)
        print("Mission Rank:", rank)

        #mission 2
        print("\n| MISSION 2 - VS SPECTRE |")
        if difficulty == "EASY MODE":
            enemy_health = 75
            enemy_range = (1,10)
        elif difficulty == "MEDIUM MODE":
            enemy_health = 100
            enemy_range = (10, 20)
        else:
            enemy_health = 150
            enemy_range = (20,30)
        victory = combat(player, "Spectre Bot", enemy_health, enemy_range)

        if victory:
            player.xp += 150
            missions_complete += 1
            update_level(player)

            print("\nMission Completed!")
            print("You gained 150 XP.")
            print("MISSIONS COMPLETED:", missions_complete)
            print("TOTAL XP:", player.xp)
            print("YOUR HEALTH:", player.health)

            upgrade_hint("Ash")
            shop(player)

            if missions_complete >= 2:
                print("\nMISSION 3 UNLOCKED!")

                #mission 3
                print("\n| MISSION 3 - VS ASH |")
                if difficulty == "EASY MODE":
                    enemy_health2 = 90
                    enemy_range2 = (5, 15)
                elif difficulty == "MEDIUM MODE":
                    enemy_health2 = 125
                    enemy_range2 = (15, 25)
                else:
                    enemy_health2 = 150
                    enemy_range2 = (25, 40)
                victory2 = combat(player, "Ash", enemy_health2, enemy_range2)

                if victory2:
                    player.xp += 200
                    missions_complete += 1
                    update_level(player)
                    print("\nMISSION 3 COMPLETE!")
                    print("You gained 200 XP!")
                    print("TOTAL XP:", player.xp)
                    print("CURRENT LEVEL:", player.level)
                    upgrade_hint("Reaper")
                    shop(player)

                    #mission 4
                    print("\n| MISSION 4 UNLOCKED! |")
                    print("\n| MISSION 4 - VS REAPER |")

                    if difficulty == "EASY MODE":
                        enemy_health3 = 150
                        enemy_range3 = (10, 20)
                    elif difficulty == "MEDIUM MODE":
                        enemy_health3 = 200
                        enemy_range3 = (20, 30)
                    elif difficulty == "HARD MODE":
                        enemy_health3 = 250
                        enemy_range3 = (35, 45)

                    victory3 = combat(player, "Reaper", enemy_health3, enemy_range3)
                    if victory3:
                        player.xp += 200
                        missions_complete += 1
                        update_level(player)
                        print("\nMISSION 4 COMPLETE!")
                        print("You gained 200 XP!")
                        print("TOTAL XP:", player.xp)
                        print("CURRENT LEVEL:", player.level)
                        upgrade_hint("Viper")
                        shop(player)


                        # mission 5
                        print("\n| MISSION 5 UNLOCKED! |")
                        if difficulty == "EASY MODE":
                            enemy_health4 = 200
                            enemy_range4 = (15, 25)
                        elif difficulty == "MEDIUM MODE":
                            enemy_health4 = 220
                            enemy_range4 = (25, 35)
                        elif difficulty == "HARD MODE":
                            enemy_health4 = 280
                            enemy_range4 = (35, 45)

                        victory5 = combat(player, "Viper", enemy_health4, enemy_range4)
                        if victory5:
                            player.xp += 300
                            missions_complete += 1
                            update_level(player)
                            print("\n| MISSION 5 COMPLETE! |")
                            print("You gained 300 XP!")
                            print("TOTAL XP:", player.xp)
                            print("FINAL LEVEL:", player.level)
                            print("\n You completed all CAMPAIGNS!")
                            print("All enemies have been defeated.")
                            print("Goodbye,", player.name, "your journey ends here.")
                            #debrief
                            print("| FINAL PILOT STATISTICS |")
                            print("\nPILOT:", player.name)
                            print("MISSIONS COMPLETED:", missions_complete)
                            print("FINAL XP:", player.xp)
                            print("FINAL LEVEL:", player.level)
                            print("WEAPON LEVEL:", player.weapon_level)
                            print("ARMOR LEVEL:", player.armor_level)
                            print("DIFFICULTY:", difficulty)
                            print("\n| STATUS: DISCHARGED |")

                    else:
                        print("\nMission ended.")
                        print("Return to the main menu to try again.")
                else:
                    print("\nMission ended.")
                    print("Return to the main menu to try again.")
            else:
                print("\nMission ended.")
                print("Return to the main menu to try again.")

    #stats
    elif choice == "2":
        print("\n| PILOT STATISTICS |")
        print("PILOT:", player.name)
        print("HEALTH:", player.health)
        print("XP:", player.xp)
        print("LEVEL:", player.level)
        print("WEAPON DAMAGE:", player.weapon_damage)
        print("WEAPON LEVEL:", player.weapon_level)
        print("ARMOR LEVEL:", player.armor_level)
        print("ACCURACY:", accuracy, "%")
        print("MISSIONS COMPLETED:", missions_complete)
        print("DIFFICULTY:", difficulty)
        continue

    #help menu
    elif choice == "3":
        print("\n| HELP & HOW TO PLAY |")
        print("\n1. Most options are either yes or no questions, or a selection of 1 through 3.")
        print("2. Each difficulty level determines how much health player or enemy has, and how much damage they can deal.")
        print("3. You gain XP through missions.")
        print("4. Each win fully restores your health.")
        print("5. After each battle, you can choose to enter the shop.")
        print("6. You can upgrade 1 choice in the shop: your weapon or shield.")
        print("7. Defeating enemies unlocks new missions. There are 5 missions in total.")
        print("8. Choose ATTACK, DEFEND, or RETREAT during combat.")
        print("9. Attacking will generate a random number of damage, from enemy and player alike.")
        print("10. Defending will allow the player to gain HP, however, there is a chance for enemies to pierce your shield!")
        print("11. Retreating during combat skips a turn. However, there is a 50/50 chance the enemy will catch you off guard.")
        print("Good luck, PILOT.")
        continue

    #end or quit
    elif choice == "4":
        print("\nQUITTING...")
        print("Thanks for playing PYTHONFALL!")
    break