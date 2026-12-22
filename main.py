import random


FINAL_BOSS_ROUND = 15
FINAL_BOSS_NAME = "Ancient Dragon"


# To add an enemy later, add another entry here.
# min_round controls when the enemy can first appear.
# Repeating an action makes that action more likely.
ENEMY_TYPES = {
    "Goblin": {
        "min_round": 1,
        "max_hp": 45,
        "damage_bonus": 0,
        "actions": ["quick", "quick", "attack", "block"],
    },
    "Slime": {
        "min_round": 2,
        "max_hp": 35,
        "damage_bonus": 0,
        "actions": ["quick", "quick", "block"],
    },
    "Bandit": {
        "min_round": 3,
        "max_hp": 60,
        "damage_bonus": 1,
        "actions": ["quick", "attack", "attack", "block"],
    },
    "Wolf": {
        "min_round": 4,
        "max_hp": 55,
        "damage_bonus": 1,
        "actions": ["quick", "quick", "attack", "lunge"],
    },
    "Orc": {
        "min_round": 5,
        "max_hp": 80,
        "damage_bonus": 2,
        "actions": ["attack", "attack", "heavy", "block"],
    },
    "Troll": {
        "min_round": 6,
        "max_hp": 100,
        "damage_bonus": 3,
        "actions": ["attack", "heavy", "heavy", "heal"],
    },
    "Vampire": {
        "min_round": 8,
        "max_hp": 95,
        "damage_bonus": 4,
        "actions": ["quick", "heavy", "heal", "life_steal", "life_steal", "block"],
    },
    "Demon": {
        "min_round": 10,
        "max_hp": 120,
        "damage_bonus": 6,
        "actions": ["attack", "heavy", "fire_attack", "fire_attack", "life_steal", "block"],
    },
    "Dragon": {
        "min_round": 12,
        "max_hp": 150,
        "damage_bonus": 8,
        "actions": ["attack", "fire_breath", "fire_breath", "heal"],
    },
    "Lich": {
        "min_round": 13,
        "max_hp": 130,
        "damage_bonus": 5,
        "actions": ["attack", "curse", "drain_soul", "block"],
    },
    "Ancient Dragon": {
        "min_round": 15,
        "max_hp": 200,
        "damage_bonus": 10,
        "actions": ["attack", "fire_breath", "thunder_clap", "life_steal"],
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
        "max_stacks": 5,
        "effects": {"damage_bonus": 2},
    },
    "vitality": {
        "name": "Vitality",
        "description": "+12 maximum HP and heal 12 HP now.",
        "rarity": 10,
        "unique": False,
        "max_stacks": 5,
        "effects": {"max_hp": 12, "hp": 12},
    },
    "tough_skin": {
        "name": "Tough Skin",
        "description": "Take 1 less damage from enemy attacks.",
        "rarity": 10,
        "unique": False,
        "max_stacks": 5,
        "effects": {"damage_reduction": 1},
    },
    "critical_training": {
        "name": "Critical Training",
        "description": "+5% critical-hit chance (maximum 50%).",
        "rarity": 8,
        "unique": False,
        "max_stacks": 6,
        "effects": {"crit_chance": 5},
    },
    "field_medicine": {
        "name": "Field Medicine",
        "description": "Heal 7 HP after every victory.",
        "rarity": 8,
        "unique": False,
        "max_stacks": 4,
        "effects": {"victory_heal": 7},
    },
    "healing_potion": {
        "name": "Healing Potion",
        "description": "+1 heal per battle.",
        "rarity": 6,
        "unique": True,
        "effects": {"extra_heal": 1},
    },
    "poisoned_blade": {
        "name": "Poisoned Blade",
        "description": "Your attacks have a 20% chance to poison an enemy for 4 damage per turn for 3 turns.",
        "rarity": 1,
        "unique": True,
        "conflicts": "fire_blade",
        "effects": {"poison_chance": 20},
    },
    "poisoned_blade_plus": {
        "name": "Poisoned Blade+",
        "description": "Your attacks have a 40% chance to poison an enemy for 4 damage per turn for 3 turns.",
        "rarity": 1,
        "unique": True,
        "requires": "poisoned_blade",
        "conflicts": "fire_blade",
        "effects": {"poison_chance": 20},
    },
    "fire_blade": {
        "name": "Fire Blade",
        "description": "Your attacks have a 20% chance to burn an enemy for 7 damage per turn for 2 turns.",
        "rarity": 1,
        "unique": True,
        "conflicts": "poisoned_blade",
        "effects": {"burn_chance": 20},
    },
    "fire_blade_plus": {
        "name": "Fire Blade+",
        "description": "Your attacks have a 40% chance to burn an enemy for 7 damage per turn for 2 turns.",
        "rarity": 1,
        "unique": True,
        "requires": "fire_blade",
        "conflicts": "poisoned_blade",
        "effects": {"burn_chance": 20},
    },
    "ice_blade": {
        "name": "Ice Blade",
        "description": "Your attacks have a 20% chance to stun the enemy for 1 turn.",
        "rarity": 1,
        "unique": True,
        "conflicts": "fire_blade",
        "effects": {"stun_chance": 20},
    },
    "ice_blade_plus": {
        "name": "Ice Blade+",
        "description": "Your attacks have a 40% chance to stun the enemy for 1 turn.",
        "rarity": 1,
        "unique": True,
        "requires": "ice_blade",
        "conflicts": "fire_blade",
        "effects": {"stun_chance": 20},
    },
    "life_steal": {
        "name": "Life Steal",
        "description": "Your attacks heal you for 30% of damage dealt.",
        "rarity": 2,
        "unique": True,
        "effects": {"life_steal_percent": 30},
    },
    "double_strike": {
        "name": "Double Strike",
        "description": "Your normal attack hits twice for 60% damage each.",
        "rarity": 4,
        "unique": True,
        "effects": {"double_strike": True},
    },
    "berserker_rage": {
        "name": "Berserker Rage",
        "description": "+5 damage but you take 2 more damage from all attacks.",
        "rarity": 5,
        "unique": True,
        "requires": "power_training",
        "effects": {"damage_bonus": 5, "damage_taken_bonus": 2},
    },
    "divine_shield": {
        "name": "Divine Shield",
        "description": "Once per battle, block all damage from the next attack.",
        "rarity": 2,
        "unique": True,
        "effects": {"divine_shield": True},
    },
    "thunder_strike": {
        "name": "Thunder Strike",
        "description": "New move: Thunder Strike (60% hit chance, 35-50 damage).",
        "rarity": 1,
        "unique": True,
        "effects": {"thunder_strike": True},
    },
}


def choose_enemy(enemy_number):
    """Choose this battle's enemy, forcing the final boss on the last round."""

    if enemy_number >= FINAL_BOSS_ROUND:
        data = ENEMY_TYPES[FINAL_BOSS_NAME]
        return FINAL_BOSS_NAME, data

    unlocked = []

    for name, data in ENEMY_TYPES.items():
        if data["min_round"] <= enemy_number:
            unlocked.append((name, data))

    # Round 1 is only a Goblin. From later rounds, older weak enemies stop appearing.
    return random.choice(unlocked[-2:])


def create_enemy(enemy_number):
    """Create one enemy and its battle-only status values."""

    name, data = choose_enemy(enemy_number)

    # Repeated encounters get a little tougher without spiking too hard.
    health_bonus = max(0, enemy_number - data["min_round"]) * 2
    max_hp = data["max_hp"] + health_bonus

    return {
        "name": name,
        "data": data,
        "enemy_number": enemy_number,
        "hp": max_hp,
        "max_hp": max_hp,
        "blocking": False,
        "charging": False,
        "charging_action": None,
        "poison_turns": 0,
        "burn_turns": 0,
        "stunned": False,
    }


def enemy_damage_bonus(enemy):
    """Damage bonus for this specific encounter."""

    data = enemy["data"]
    repeat_bonus = max(0, enemy["enemy_number"] - data["min_round"])
    return data["damage_bonus"] + repeat_bonus


def effective_max_hp(player):
    """Current maximum HP after temporary penalties such as Lich's curse."""

    return max(50, player["max_hp"] - player.get("max_hp_penalty", 0))


def heal_player(player, amount):
    """Heal the player without exceeding the effective maximum HP."""

    before = player["hp"]
    player["hp"] = min(effective_max_hp(player), player["hp"] + amount)
    return player["hp"] - before


def apply_life_steal(player, damage):
    """Heal the player for a percentage of damage dealt."""

    percent = player.get("life_steal_percent", 0)
    if damage <= 0 or percent <= 0:
        return

    stolen = int(damage * percent / 100)
    if stolen <= 0:
        return

    healed = heal_player(player, stolen)
    if healed > 0:
        print(f"Life steal healed you for {healed} HP!")


def end_battle_statuses(player):
    """Clear statuses that should not carry into the next battle."""

    player["blocking"] = False
    player["divine_shield_active"] = False
    player["max_hp_penalty"] = 0


def player_normal_attack(player, enemy):
    """Normal attack with the player's critical-hit chance."""

    # Handle double strike
    if player["double_strike"]:
        total_damage = 0
        for _ in range(2):
            if random.randint(1, 100) <= player["crit_chance"]:
                damage = int((random.randint(24, 36) + player["damage_bonus"]) * 0.6)
                print("Critical hit!")
            else:
                damage = int((random.randint(12, 18) + player["damage_bonus"]) * 0.6)

            if enemy["blocking"]:
                damage //= 2

            total_damage += damage

        if enemy["blocking"]:
            enemy["blocking"] = False
            print(f"The {enemy['name']} blocked some of your damage!")

        return total_damage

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


def player_thunder_strike(player, enemy):
    """Thunder Strike: high damage, 60% hit chance."""

    if random.randint(1, 100) > 60:
        print("Your thunder strike missed!")
        return 0

    if random.randint(1, 100) <= player["crit_chance"]:
        damage = random.randint(55, 70) + player["damage_bonus"]
        print("Critical thunder strike!")
    else:
        damage = random.randint(35, 50) + player["damage_bonus"]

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

    return random.randint(5 + damage_bonus, 9 + damage_bonus)


def enemy_normal_attack(damage_bonus):
    """Regular enemy attack."""

    return random.randint(8 + damage_bonus, 14 + damage_bonus)


def enemy_heavy_attack(damage_bonus):
    """Enemy heavy attack: 60% chance to hit."""

    if random.randint(1, 100) <= 60:
        return random.randint(12 + damage_bonus, 20 + damage_bonus)

    return 0


def enemy_turn(player, enemy):
    """Choose and perform one enemy action."""

    # If enemy is stunned, skip turn
    if enemy.get("stunned"):
        enemy["stunned"] = False
        enemy["charging"] = False
        enemy["charging_action"] = None
        print(f"The {enemy['name']} is stunned and its charge is disrupted!")
        return

    # If enemy was charging, execute the charged attack
    if enemy.get("charging"):
        action = enemy["charging_action"]
        enemy["charging"] = False
        enemy["charging_action"] = None
        print(f"The {enemy['name']} releases its charged attack!")

        enemy_bonus = enemy_damage_bonus(enemy)

        # Execute the charged attack based on action type
        if action == "heavy":
            if random.randint(1, 100) <= 60:
                damage = random.randint(18 + enemy_bonus, 28 + enemy_bonus)
            else:
                damage = 0
                print(f"The {enemy['name']}'s heavy attack missed!")
                # Turn ends after missing charged attack
                return

        elif action == "fire_attack":
            damage = random.randint(15 + enemy_bonus, 24 + enemy_bonus)
            print(f"The {enemy['name']} unleashed a fire attack!")

        elif action == "fire_breath":
            damage = random.randint(22 + enemy_bonus, 34 + enemy_bonus)
            print(f"The {enemy['name']} unleashed devastating fire breath!")

        elif action == "thunder_clap":
            damage = random.randint(30 + enemy_bonus, 45 + enemy_bonus)
            print(f"The {enemy['name']} unleashed a devastating thunder clap!")

        else:
            # Unknown charging action, just skip turn
            return

        # Apply damage from charged attack
        if player["blocking"]:
            damage //= 2
            player["blocking"] = False
            print("You blocked some of the damage!")

        if player["divine_shield_active"]:
            damage = 0
            player["divine_shield_active"] = False
            print("Your divine shield blocked all damage!")
            # Turn ends after divine shield blocks
            return

        damage += player["damage_taken_bonus"]
        damage = max(1, damage - player["damage_reduction"])
        player["hp"] -= damage
        print(f"The {enemy['name']} dealt {damage} damage!")
        # Turn ends after charged attack
        return

    # Normal turn - choose a random action
    action = random.choice(enemy["data"]["actions"])
    enemy_bonus = enemy_damage_bonus(enemy)

    if action == "quick":
        damage = enemy_quick_attack(enemy_bonus)
        print(f"The {enemy['name']} used a quick attack!")

    elif action == "attack":
        damage = enemy_normal_attack(enemy_bonus)
        print(f"The {enemy['name']} attacked!")

    elif action == "heavy":
        # Heavy attack charges for 1 turn, then deals increased damage
        enemy["charging"] = True
        enemy["charging_action"] = "heavy"
        print(f"The {enemy['name']} is charging up a heavy attack!")
        return

    elif action == "block":
        enemy["blocking"] = True
        print(f"The {enemy['name']} prepares to block your next attack!")
        return

    elif action == "fire_attack":
        # Fire attack charges for 1 turn, then deals increased damage
        enemy["charging"] = True
        enemy["charging_action"] = "fire_attack"
        print(f"The {enemy['name']} is charging up a fire attack!")
        return

    elif action == "fire_breath":
        # Fire breath charges for 1 turn, then deals massive damage
        enemy["charging"] = True
        enemy["charging_action"] = "fire_breath"
        print(f"The {enemy['name']} is charging up fire breath!")
        return

    elif action == "life_steal":
        damage = random.randint(10 + enemy_bonus, 16 + enemy_bonus)
        stolen = min(damage // 2, player["hp"])
        enemy["hp"] = min(enemy["max_hp"], enemy["hp"] + stolen)
        print(f"The {enemy['name']} used life steal and recovered {stolen} HP!")

    elif action == "lunge":
        # Wolf lunge: high damage but lowers enemy defense next turn
        damage = random.randint(12 + enemy_bonus, 18 + enemy_bonus)
        print(f"The {enemy['name']} lunged at you!")

    elif action == "curse":
        # Lich curse: reduces the player's max HP until the battle ends.
        damage = random.randint(6 + enemy_bonus, 10 + enemy_bonus)
        max_penalty = max(0, player["max_hp"] - 50)
        player["max_hp_penalty"] = min(max_penalty, player.get("max_hp_penalty", 0) + 5)
        player["hp"] = min(player["hp"], effective_max_hp(player))
        print(f"The {enemy['name']} cursed you! Your max HP is reduced for this battle!")

    elif action == "drain_soul":
        # Lich drain soul: moderate damage and heals enemy for half damage
        damage = random.randint(10 + enemy_bonus, 16 + enemy_bonus)
        stolen = min(damage // 2, player["hp"])
        enemy["hp"] = min(enemy["max_hp"], enemy["hp"] + stolen)
        print(f"The {enemy['name']} drained your soul and recovered {stolen} HP!")

    elif action == "thunder_clap":
        # Ancient Dragon thunder clap: charges for 1 turn, then massive AOE damage
        enemy["charging"] = True
        enemy["charging_action"] = "thunder_clap"
        print(f"The {enemy['name']} is gathering thunder energy!")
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

    # Handle divine shield
    if player["divine_shield_active"]:
        damage = 0
        player["divine_shield_active"] = False
        print("Your divine shield blocked all damage!")
        return

    # Apply damage_taken_bonus (from berserker rage)
    damage += player["damage_taken_bonus"]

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


def try_to_burn(player, enemy):
    """Try to burn an enemy after a successful player attack."""

    if player["burn_chance"] == 0:
        return

    if random.randint(1, 100) <= player["burn_chance"]:
        enemy["burn_turns"] = 2
        print(f"The {enemy['name']} was burned!")


def try_to_stun(player, enemy):
    """Try to stun an enemy after a successful player attack."""

    if player["stun_chance"] == 0:
        return

    if random.randint(1, 100) <= player["stun_chance"]:
        enemy["stunned"] = True
        print(f"The {enemy['name']} was stunned!")


def resolve_player_attack(player, enemy, damage):
    """Apply a player attack's damage, life steal, and on-hit statuses."""

    if damage <= 0:
        return

    enemy["hp"] -= damage
    print(f"You dealt {damage} damage!")
    apply_life_steal(player, damage)
    try_to_poison(player, enemy)
    try_to_burn(player, enemy)
    try_to_stun(player, enemy)


def apply_poison(enemy):
    """Deal poison damage at the end of an enemy turn."""

    if enemy["poison_turns"] > 0:
        poison_damage = 4
        enemy["hp"] -= poison_damage
        enemy["poison_turns"] -= 1
        print(f"Poison dealt {poison_damage} damage to the {enemy['name']}!")


def apply_burn(enemy):
    """Deal burn damage at the end of an enemy turn."""

    if enemy["burn_turns"] > 0:
        burn_damage = 7
        enemy["hp"] -= burn_damage
        enemy["burn_turns"] -= 1
        print(f"Burn dealt {burn_damage} damage to the {enemy['name']}!")


def get_skill_choices(player):
    """Return two different weighted skill choices."""

    eligible = []

    for skill_id, skill in SKILLS.items():
        max_stacks = skill.get("max_stacks")
        if max_stacks is not None and player.get("skill_counts", {}).get(skill_id, 0) >= max_stacks:
            continue

        if not skill["unique"] or skill_id not in player["owned_skills"]:
            # Check for conflicts
            if "conflicts" in skill:
                conflict_skill = skill["conflicts"]
                if conflict_skill in player["owned_skills"]:
                    continue
            # Check requires
            if "requires" in skill:
                required = skill["requires"]
                if required not in player["owned_skills"]:
                    continue
            eligible.append(skill_id)

    choices = []

    while len(choices) < 2 and eligible:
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
    player["hp"] = min(effective_max_hp(player), player["hp"])
    player["owned_skills"].add(skill_id)
    player.setdefault("skill_counts", {})
    player["skill_counts"][skill_id] = player["skill_counts"].get(skill_id, 0) + 1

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

    recovery = 5 + player["victory_heal"]
    recovered = heal_player(player, recovery)

    if recovered > 0:
        print(f"You recovered {recovered} HP between battles!")


def show_player_stats(player):
    """Display the most useful permanent player stats."""

    max_hp = effective_max_hp(player)
    statuses = []
    if player.get("blocking"):
        statuses.append("Blocking")
    if player.get("divine_shield_active"):
        statuses.append("Divine Shield")
    penalty = player.get("max_hp_penalty", 0)
    if penalty > 0:
        statuses.append(f"Cursed -{penalty} max HP")
    status_text = f" | {' | '.join(statuses)}" if statuses else ""

    print(
        f"HP {player['hp']}/{max_hp} | "
        f"Attack bonus +{player['damage_bonus']} | "
        f"Crit {player['crit_chance']}% | "
        f"Armor {player['damage_reduction']}{status_text}"
    )


def enemy_status_text(enemy):
    """Return a compact status summary for the enemy HUD."""

    statuses = []
    if enemy.get("blocking"):
        statuses.append("Blocking")
    if enemy.get("charging"):
        action = str(enemy.get("charging_action", "attack")).replace("_", " ")
        statuses.append(f"Charging {action}")
    if enemy.get("stunned"):
        statuses.append("Stunned")
    if enemy.get("poison_turns", 0) > 0:
        statuses.append(f"Poisoned ({enemy['poison_turns']} turns)")
    if enemy.get("burn_turns", 0) > 0:
        statuses.append(f"Burning ({enemy['burn_turns']} turns)")
    return ", ".join(statuses)


def play_campaign():
    player = {
        "hp": 100,
        "max_hp": 100,
        "damage_bonus": 0,
        "crit_chance": 10,
        "damage_reduction": 0,
        "damage_taken_bonus": 0,
        "poison_chance": 0,
        "burn_chance": 0,
        "stun_chance": 0,
        "life_steal_percent": 0,
        "victory_heal": 0,
        "extra_heal": 0,
        "double_strike": False,
        "divine_shield": False,
        "divine_shield_active": False,
        "thunder_strike": False,
        "blocking": False,
        "owned_skills": set(),
        "skill_counts": {},
        "max_hp_penalty": 0,
        "attack_type": "normal",
    }
    end_battle_statuses(player)

    turn = 1
    enemy_number = 1
    enemy = create_enemy(enemy_number)
    heals_left = 2
    won = False

    print("Welcome to Tiny Battle!")
    print(f"Defeat {FINAL_BOSS_NAME} in {FINAL_BOSS_ROUND} battles to win!")
    print("Tip: block charged attacks, heal before you're low, and remember heavy attacks can miss.")
    print(f"A {enemy['name']} approaches!")

    def finish_victory():
        nonlocal enemy_number, enemy, heals_left, turn, won
        end_battle_statuses(player)
        if enemy_number >= FINAL_BOSS_ROUND:
            won = True
            return
        choose_skill(player)
        reward_victory_healing(player)
        enemy_number += 1
        enemy = create_enemy(enemy_number)
        heals_left = 2 + player["extra_heal"]
        end_battle_statuses(player)
        print(f"\nA {enemy['name']} approaches!")
        if enemy_number == FINAL_BOSS_ROUND:
            print("The final battle begins!")
        turn += 1

    while player["hp"] > 0 and not won:
        print(f"\n--- Turn {turn} | Enemy {enemy_number} ---")
        show_player_stats(player)
        print(f"{enemy['name']} HP: {enemy['hp']}/{enemy['max_hp']}")
        enemy_status = enemy_status_text(enemy)
        if enemy_status:
            print(f"{enemy['name']} status: {enemy_status}")
        print(f"Heals left this battle: {heals_left}")

        print("\nWhat do you want to do?")
        attack_name = "Attack"
        if player["stun_chance"] > 0:
            if player["burn_chance"] > 0:
                attack_name = "Ice & Fire Attack"
            elif player["poison_chance"] > 0:
                attack_name = "Ice & Poison Attack"
            else:
                attack_name = "Ice Attack"
        elif player["burn_chance"] > 0 and player["poison_chance"] > 0:
            attack_name = "Attack (Fire & Poison)"
        elif player["burn_chance"] > 0:
            attack_name = "Fire Attack"
        elif player["poison_chance"] > 0:
            attack_name = "Poison Attack"

        print(f"1. {attack_name}")
        print("2. Heavy attack (55% hit chance)")

        menu_offset = 0
        if player["thunder_strike"]:
            print("3. Thunder Strike (60% hit chance)")
            menu_offset = 1

        block_num = 3 + menu_offset
        heal_num = 4 + menu_offset
        shield_num = 5 + menu_offset

        print(f"{block_num}. Block")
        print(f"{heal_num}. Heal")

        if player["divine_shield"] and not player["divine_shield_active"]:
            print(f"{shield_num}. Activate Divine Shield")

        while True:
            choice = input("> ").strip().lower()

            if choice in ("1", "attack"):
                damage = player_normal_attack(player, enemy)
                resolve_player_attack(player, enemy, damage)
                break

            elif choice in ("2", "heavy", "heavy attack"):
                damage = player_heavy_attack(player, enemy)
                resolve_player_attack(player, enemy, damage)
                break

            elif choice == "3" and player["thunder_strike"]:
                damage = player_thunder_strike(player, enemy)
                resolve_player_attack(player, enemy, damage)
                break

            elif choice == str(block_num) or choice == "block":
                player["blocking"] = True
                print("You prepare to block the next enemy attack!")
                break

            elif choice == str(heal_num) or choice == "heal":
                if heals_left == 0:
                    print("You have no heals left in this battle.")
                    continue
                if player["hp"] >= effective_max_hp(player):
                    print("You are already at full HP.")
                    continue
                heal = random.randint(20, 28)
                healed = heal_player(player, heal)
                heals_left -= 1
                print(f"You healed {healed} HP!")
                break

            elif choice == str(shield_num) and player["divine_shield"] and not player["divine_shield_active"]:
                player["divine_shield_active"] = True
                print("Your divine shield is active! It will block the next attack.")
                break

            else:
                print("That is not a valid command.")

        if enemy["hp"] <= 0:
            print(f"\nYou defeated the {enemy['name']}!")
            finish_victory()
            if won:
                break
            continue

        enemy_turn(player, enemy)
        apply_poison(enemy)
        apply_burn(enemy)

        if enemy["hp"] <= 0:
            print(f"\nThe {enemy['name']} was defeated!")
            finish_victory()
            if won:
                break
            continue

        if player["hp"] <= 0:
            break

        turn += 1

    if won:
        print("\nVictory! You defeated the Ancient Dragon and saved the arena!")
        print(f"Final HP: {player['hp']}/{effective_max_hp(player)}")
        return True, FINAL_BOSS_ROUND

    print("\nYou lose!")
    print(f"You defeated {enemy_number - 1} enemy(s).")
    return False, enemy_number - 1


def main():
    while True:
        play_campaign()
        again = input("\nPlay again? (y/n) > ").strip().lower()
        if again not in ("y", "yes"):
            break
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
