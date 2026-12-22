import random


# To add an enemy later, add another entry here.
# min_round controls when the enemy can first appear.
# Repeating an action makes that action more likely.
ENEMY_TYPES = {
    "Goblin": {
        "min_round": 1,
        "max_hp": 45,
        "damage_bonus": 0,
        "actions": ["quick", "quick", "quick", "block"],
    },
    "Bandit": {
        "min_round": 2,
        "max_hp": 60,
        "damage_bonus": 1,
        "actions": ["quick", "attack", "attack", "block"],
    },
    "Orc": {
        "min_round": 3,
        "max_hp": 80,
        "damage_bonus": 2,
        "actions": ["attack", "attack", "heavy", "block"],
    },
    "Troll": {
        "min_round": 4,
        "max_hp": 100,
        "damage_bonus": 3,
        "actions": ["attack", "heavy", "heavy", "heal"],
    },
    "Vampire": {
        "min_round": 5,
        "max_hp": 95,
        "damage_bonus": 4,
        "actions": ["quick", "heavy", "heal", "heal", "block"],
    },
    "Demon": {
        "min_round": 7,
        "max_hp": 120,
        "damage_bonus": 6,
        "actions": ["attack", "heavy", "heavy", "block"],
    },
    "Dragon": {
        "min_round": 9,
        "max_hp": 150,
        "damage_bonus": 8,
        "actions": ["attack", "heavy", "heavy", "heal"],
    },
}


# Skills are data, too.  This makes new skills easy to add.
# A rarity of 1 is much less likely than a rarity of 12.
SKILLS = {
    "power_training": {
        "name": "Power Training",
        "description": "+2 damage to every player attack.",
        "rarity": 12,
        "unique": False,
        "effects": {"damage_bonus": 2},
    },
    "vitality": {
        "name": "Vitality",
        "description": "+12 maximum HP and heal 12 HP now.",
        "rarity": 10,
        "unique": False,
        "effects": {"max_hp": 12, "hp": 12},
    },
    "tough_skin": {
        "name": "Tough Skin",
        "description": "Take 1 less damage from enemy attacks.",
        "rarity": 10,
        "unique": False,
        "effects": {"damage_reduction": 1},
    },
    "critical_training": {
        "name": "Critical Training",
        "description": "+5% critical-hit chance (maximum 50%).",
        "rarity": 8,
        "unique": False,
        "effects": {"crit_chance": 5},
    },
    "field_medicine": {
        "name": "Field Medicine",
        "description": "Heal 7 HP after every victory.",
        "rarity": 8,
        "unique": False,
        "effects": {"victory_heal": 7},
    },
    "poisoned_blade": {
        "name": "Poisoned Blade",
        "description": "Your attacks have a 20% chance to poison an enemy for 4 damage over 3 turns.",
        "rarity": 1,
        "unique": True,
        "effects": {"poison_chance": 20},
    },
}


def choose_enemy(enemy_number):
    """Choose from the two strongest enemy types unlocked so far."""

    unlocked = []

    for name, data in ENEMY_TYPES.items():
        if data["min_round"] <= enemy_number:
            unlocked.append((name, data))

    # Round 1 is only a Goblin. From later rounds, older weak enemies stop appearing.
    return random.choice(unlocked[-2:])


def create_enemy(enemy_number):
    """Create one enemy and its battle-only status values."""

    name, data = choose_enemy(enemy_number)

    # A small health increase keeps repeat encounters challenging.
    health_bonus = (enemy_number - data["min_round"]) * 3
    max_hp = data["max_hp"] + health_bonus

    return {
        "name": name,
        "data": data,
        "hp": max_hp,
        "max_hp": max_hp,
        "blocking": False,
        "poison_turns": 0,
    }


def player_normal_attack(player, enemy):
    """Normal attack with the player's critical-hit chance."""

    if random.randint(1, 100) <= player["crit_chance"]:
        damage = random.randint(24, 36) + player["damage_bonus"]
        print("Critical hit!")
    else:
        damage = random.randint(12, 18) + player["damage_bonus"]

    if enemy["blocking"]:
        damage //= 2
        enemy["blocking"] = False
        print(f"The {enemy['name']} blocked some of your damage!")

    return damage


def player_heavy_attack(player, enemy):
    """Heavy attack: stronger, but it has only a 55% chance to hit."""

    if random.randint(1, 100) > 55:
        print("Your heavy attack missed!")
        return 0

    if random.randint(1, 100) <= player["crit_chance"]:
        damage = random.randint(46, 62) + player["damage_bonus"]
        print("Critical heavy hit!")
    else:
        damage = random.randint(28, 42) + player["damage_bonus"]

    if enemy["blocking"]:
        damage //= 2
        enemy["blocking"] = False
        print(f"The {enemy['name']} blocked some of your damage!")

    return damage


def enemy_quick_attack(damage_bonus):
    """Fast but low-damage enemy attack."""

    return random.randint(3 + damage_bonus, 7 + damage_bonus)


def enemy_normal_attack(damage_bonus):
    """Regular enemy attack."""

    return random.randint(5 + damage_bonus, 11 + damage_bonus)


def enemy_heavy_attack(damage_bonus):
    """Enemy heavy attack: 60% chance to hit."""

    if random.randint(1, 100) <= 60:
        return random.randint(12 + damage_bonus, 20 + damage_bonus)

    return 0


def enemy_turn(player, enemy):
    """Choose and perform one enemy action."""

    action = random.choice(enemy["data"]["actions"])
    enemy_bonus = enemy["data"]["damage_bonus"] + (enemy["data"]["min_round"] - 1)

    if action == "quick":
        damage = enemy_quick_attack(enemy_bonus)
        print(f"The {enemy['name']} used a quick attack!")

    elif action == "attack":
        damage = enemy_normal_attack(enemy_bonus)
        print(f"The {enemy['name']} attacked!")

    elif action == "heavy":
        damage = enemy_heavy_attack(enemy_bonus)

        if damage == 0:
            print(f"The {enemy['name']}'s heavy attack missed!")
            return

        print(f"The {enemy['name']} used a heavy attack!")

    elif action == "block":
        enemy["blocking"] = True
        print(f"The {enemy['name']} prepares to block your next attack!")
        return

    else:  # The only remaining action is heal.
        heal = random.randint(8, 15)
        enemy["hp"] = min(enemy["max_hp"], enemy["hp"] + heal)
        print(f"The {enemy['name']} healed {heal} HP!")
        return

    if player["blocking"]:
        damage //= 2
        player["blocking"] = False
        print("You blocked some of the damage!")

    # Tough Skin is applied after block so both effects work together.
    damage = max(1, damage - player["damage_reduction"])
    player["hp"] -= damage
    print(f"The {enemy['name']} dealt {damage} damage!")


def try_to_poison(player, enemy):
    """Try to poison an enemy after a successful player attack."""

    if player["poison_chance"] == 0:
        return

    if random.randint(1, 100) <= player["poison_chance"]:
        enemy["poison_turns"] = 3
        print(f"The {enemy['name']} was poisoned!")


def apply_poison(enemy):
    """Deal poison damage at the end of an enemy turn."""

    if enemy["poison_turns"] > 0:
        poison_damage = 4
        enemy["hp"] -= poison_damage
        enemy["poison_turns"] -= 1
        print(f"Poison dealt {poison_damage} damage to the {enemy['name']}!")


def get_skill_choices(player):
    """Return two different weighted skill choices."""

    eligible = []

    for skill_id, skill in SKILLS.items():
        if not skill["unique"] or skill_id not in player["owned_skills"]:
            eligible.append(skill_id)

    choices = []

    while len(choices) < 2:
        weights = [SKILLS[skill_id]["rarity"] for skill_id in eligible]
        chosen = random.choices(eligible, weights=weights, k=1)[0]
        choices.append(chosen)
        eligible.remove(chosen)

    return choices


def apply_skill(player, skill_id):
    """Apply a skill's effects to the player."""

    skill = SKILLS[skill_id]

    for stat, amount in skill["effects"].items():
        player[stat] += amount

    # Critical chance is capped so it never becomes guaranteed.
    player["crit_chance"] = min(50, player["crit_chance"])
    player["hp"] = min(player["max_hp"], player["hp"])
    player["owned_skills"].add(skill_id)

    print(f"You learned {skill['name']}!")


def choose_skill(player):
    """Show two skill rewards and let the player choose one."""

    choices = get_skill_choices(player)

    print("\nChoose one skill reward:")
    for number, skill_id in enumerate(choices, start=1):
        skill = SKILLS[skill_id]
        print(f"{number}. {skill['name']} — {skill['description']}")

    while True:
        selection = input("> ").strip()

        if selection in ("1", "2"):
            apply_skill(player, choices[int(selection) - 1])
            return

        print("Choose 1 or 2.")


def reward_victory_healing(player):
    """Give the player a small between-battle recovery."""

    before_heal = player["hp"]
    recovery = 20 + player["victory_heal"]
    player["hp"] = min(player["max_hp"], player["hp"] + recovery)
    recovered = player["hp"] - before_heal

    if recovered > 0:
        print(f"You recovered {recovered} HP between battles!")


def show_player_stats(player):
    """Display the most useful permanent player stats."""

    print(
        f"HP {player['hp']}/{player['max_hp']} | "
        f"Attack bonus +{player['damage_bonus']} | "
        f"Crit {player['crit_chance']}% | "
        f"Armor {player['damage_reduction']}"
    )


def main():
    player = {
        "hp": 100,
        "max_hp": 100,
        "damage_bonus": 0,
        "crit_chance": 10,
        "damage_reduction": 0,
        "poison_chance": 0,
        "victory_heal": 0,
        "blocking": False,
        "owned_skills": set(),
    }

    turn = 1
    enemy_number = 1
    enemy = create_enemy(enemy_number)
    heals_left = 2

    print("⚔️ Welcome to the arena! ⚔️")
    print(f"A {enemy['name']} approaches!")

    while player["hp"] > 0:
        print(f"\n--- Turn {turn} | Enemy {enemy_number} ---")
        show_player_stats(player)
        print(f"{enemy['name']} HP: {enemy['hp']}/{enemy['max_hp']}")
        print(f"Heals left this battle: {heals_left}")

        print("\nWhat do you want to do?")
        print("1. Attack")
        print("2. Heavy attack (55% hit chance)")
        print("3. Block")
        print("4. Heal")

        choice = input("> ").strip().lower()

        if choice in ("1", "attack"):
            damage = player_normal_attack(player, enemy)
            enemy["hp"] -= damage
            print(f"You dealt {damage} damage!")
            try_to_poison(player, enemy)

        elif choice in ("2", "heavy", "heavy attack"):
            damage = player_heavy_attack(player, enemy)
            enemy["hp"] -= damage

            if damage > 0:
                print(f"You dealt {damage} heavy-attack damage!")
                try_to_poison(player, enemy)

        elif choice in ("3", "block"):
            player["blocking"] = True
            print("You prepare to block the next enemy attack!")

        elif choice in ("4", "heal"):
            if heals_left == 0:
                print("You have no heals left in this battle.")
                continue

            heal = random.randint(15, 22)
            player["hp"] = min(player["max_hp"], player["hp"] + heal)
            heals_left -= 1
            print(f"You healed {heal} HP!")

        else:
            print("That is not a valid command.")
            continue

        # A defeated enemy does not get another turn.
        if enemy["hp"] <= 0:
            print(f"\nYou defeated the {enemy['name']}!")
            choose_skill(player)
            reward_victory_healing(player)

            enemy_number += 1
            enemy = create_enemy(enemy_number)
            heals_left = 2
            player["blocking"] = False

            print(f"\nA {enemy['name']} approaches!")
            turn += 1
            continue

        # Enemy turn, then poison ticks at the end of that turn.
        enemy_turn(player, enemy)
        apply_poison(enemy)

        # Poison can finish an enemy after it acted.
        if enemy["hp"] <= 0:
            print(f"\nPoison defeated the {enemy['name']}!")
            choose_skill(player)
            reward_victory_healing(player)

            enemy_number += 1
            enemy = create_enemy(enemy_number)
            heals_left = 2
            player["blocking"] = False

            print(f"\nA {enemy['name']} approaches!")
            turn += 1
            continue

        if player["hp"] <= 0:
            break

        turn += 1

    print("\nYou lose!")
    print(f"You defeated {enemy_number - 1} enemy(s).")


if __name__ == "__main__":
    main()
