import random

player_hp = 100
enemy_hp = 100
blocking = False
enemy_blocking = False
turn = 1
enemy_number = 1

print("⚔️ Welcome to the arena! ⚔️")
print("Warning! An enemy approaches!")

while True:
    print(f"\n--- Turn {turn} ---")
    print(f"\nPlayer HP: {player_hp} | Enemy HP: {enemy_hp}")
    print("What do you want to do?")
    print("1. Attack")
    print("2. Heavy attack")
    print("3. Block")
    print("4. Heal")

    choice = input("> ").lower()

    if choice in ("1", "attack"):
        roll = random.randint(1, 10)

        if roll == 1:
            damage = random.randint(20, 40)
            print("Critical hit!")
        else:
            damage = random.randint(10, 20)

        if enemy_blocking:
            damage //= 2
            enemy_blocking = False
            print("The enemy blocked some of your damage!")

        enemy_hp -= damage
        print(f"You dealt {damage} damage!")

    elif choice in ("2", "heavy attack"):
        roll = random.randint(1, 10)

        if roll <= 3:
            crit_roll = random.randint(1, 10)

            if crit_roll == 1:
                damage = random.randint(30, 60)
                print("Critical hit!")
            else:
                damage = random.randint(20, 30)
        else:
            damage = 0
            print("You missed!")

        if enemy_blocking:
            damage //= 2
            enemy_blocking = False
            print("The enemy blocked some of your damage!")

        enemy_hp -= damage
        print(f"You dealt {damage} damage!")

    elif choice in ("3", "block"):
        blocking = True
        print("You prepare to block!")

    elif choice in ("4", "heal"):
        heal = random.randint(8, 20)
        player_hp = min(100, player_hp + heal)
        print(f"You healed {heal} health!")

    else:
        print("Can't use that command—try again.")
        continue

    print(f"Enemy HP: {enemy_hp}")

    if enemy_hp <= 0:
        print(f"You defeated Enemy {enemy_number}!")

        enemy_number += 1
        enemy_hp = 100
        enemy_blocking = False
        blocking = False

        print(f"Enemy {enemy_number} approaches!")
        turn += 1
        continue

    # Enemy turn
    enemy_choice = random.randint(1, 10)

    if enemy_choice <= 6:
        enemy_damage = random.randint(10, 20)
        action = "attacked"

    elif enemy_choice <= 8:
        enemy_damage = random.randint(18, 40)
        action = "used a heavy attack"

    elif enemy_choice == 9:
        enemy_blocking = True
        print("The enemy prepares to block your next attack!")
        continue

    else:
        heal = random.randint(8, 16)
        enemy_hp = min(100, enemy_hp + heal)
        print(f"The enemy healed {heal} health!")
        continue

    if blocking:
        enemy_damage //= 2
        blocking = False
        print("You blocked some of the damage!")

    player_hp -= enemy_damage
    print(f"Enemy {action} and dealt {enemy_damage} damage!")

    if player_hp <= 0:
        print("You lose!")
        break

    turn += 1