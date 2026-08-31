import random

player_hp = 100
enemy_hp = 100

while True:

    print("⚔️ welcome to the arena ⚔️")
    print("Warning! an enemy approaches!")


# players turn
    print ("What do you want to do?")
    print ("1. attack")
    print ("2. heal")

    choice = input(">")
    if choice == "1" or choice == "attack":
       damage = random.randint(10,20)
       enemy_hp -= damage
       print (f"you Dealt {damage} damage!")
       print (f"Enemy HP: {enemy_hp}")

    elif choice == "2" or choice == "heal":
      Heal = random.randint(10,20)
      player_hp += Heal
      print (f"you Healed {Heal} Health!")

      if player_hp > 100:
          player_hp = 100
          print("Max Health!")

      print(f"player HP: {player_hp}")

    else:
       print ("cant use that command try again")

    if enemy_hp <= 0:
        print ("You Win!")
        break

# enemy turn
    if enemy_hp > 0:
        enemy_damage = random.randint(10,20)
        player_hp -= enemy_damage
        print (f"enemy dealt {enemy_damage} damage!")
        print (f"player health {player_hp}")

    if player_hp <= 0:
        print("You Lose!")
        break