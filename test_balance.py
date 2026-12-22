import contextlib
import io
import random

import main as game


def new_player():
    return {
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


def choose_reward(player):
    choices = game.get_skill_choices(player)
    if choices:
        game.apply_skill(player, random.choice(choices))


def normal_attack(player, enemy):
    damage = game.player_normal_attack(player, enemy)
    game.resolve_player_attack(player, enemy, damage)


def heavy_attack(player, enemy):
    damage = game.player_heavy_attack(player, enemy)
    game.resolve_player_attack(player, enemy, damage)


def thunder_attack(player, enemy):
    damage = game.player_thunder_strike(player, enemy)
    game.resolve_player_attack(player, enemy, damage)


def advance_after_victory(player, enemy_number, defeated):
    game.end_battle_statuses(player)
    defeated += 1
    if enemy_number >= game.FINAL_BOSS_ROUND:
        return enemy_number, None, 0, defeated, True
    choose_reward(player)
    game.reward_victory_healing(player)
    enemy_number += 1
    enemy = game.create_enemy(enemy_number)
    heals_left = 2 + player["extra_heal"]
    game.end_battle_statuses(player)
    return enemy_number, enemy, heals_left, defeated, False


def simulate_campaign(strategy="balanced", max_battles=None):
    if max_battles is None:
        max_battles = game.FINAL_BOSS_ROUND

    player = new_player()
    game.end_battle_statuses(player)
    enemy_number = 1
    enemy = game.create_enemy(enemy_number)
    heals_left = 2
    defeated = 0
    won = False
    battle_turns = 0

    heal_thresholds = {
        "aggressive": 30,
        "defensive": 45,
        "heavy": 35,
        "balanced": 40,
    }
    heal_threshold = heal_thresholds.get(strategy, 40)

    while player["hp"] > 0 and enemy_number <= max_battles:
        battle_turns += 1
        if battle_turns > 100:
            break

        if (
            player["hp"] < heal_threshold
            and heals_left > 0
            and not enemy.get("charging")
            and player["hp"] < game.effective_max_hp(player)
        ):
            heal = random.randint(20, 28)
            game.heal_player(player, heal)
            heals_left -= 1

        elif enemy.get("charging"):
            likely_kill = enemy["hp"] <= 24 + player["damage_bonus"]
            if (
                player["divine_shield"]
                and not player["divine_shield_active"]
                and player["hp"] < 70
            ):
                player["divine_shield_active"] = True
            elif likely_kill:
                normal_attack(player, enemy)
            else:
                player["blocking"] = True

        elif enemy["hp"] <= 24 + player["damage_bonus"]:
            normal_attack(player, enemy)

        elif enemy.get("blocking"):
            normal_attack(player, enemy)

        else:
            use_heavy = False
            if strategy == "heavy" and player["hp"] > 55 and random.random() < 0.75:
                use_heavy = True
            elif strategy == "aggressive" and player["hp"] > 45 and random.random() < 0.40:
                use_heavy = True
            elif strategy == "balanced" and player["hp"] > 65 and random.random() < 0.35:
                use_heavy = True

            if use_heavy:
                if player["thunder_strike"] and random.random() < 0.30:
                    thunder_attack(player, enemy)
                else:
                    heavy_attack(player, enemy)
            else:
                normal_attack(player, enemy)

        if enemy["hp"] <= 0:
            enemy_number, enemy, heals_left, defeated, won = advance_after_victory(
                player, enemy_number, defeated
            )
            battle_turns = 0
            if won or enemy is None:
                break
            continue

        game.enemy_turn(player, enemy)
        game.apply_poison(enemy)
        game.apply_burn(enemy)

        if enemy["hp"] <= 0:
            enemy_number, enemy, heals_left, defeated, won = advance_after_victory(
                player, enemy_number, defeated
            )
            battle_turns = 0
            if won or enemy is None:
                break
            continue

        if player["hp"] <= 0:
            break

    return defeated, won, player["hp"], game.effective_max_hp(player)


def run_balance_test(games=100):
    strategies = ["aggressive", "defensive", "heavy", "balanced"]

    for strategy in strategies:
        defeated_results = []
        wins = 0
        final_hps = []

        for _ in range(games):
            with contextlib.redirect_stdout(io.StringIO()):
                defeated, won, hp, max_hp = simulate_campaign(strategy)
            defeated_results.append(defeated)
            wins += int(won)
            final_hps.append(hp)

        avg_defeated = sum(defeated_results) / len(defeated_results)
        avg_hp = sum(final_hps) / len(final_hps)
        print(
            f"{strategy}: win rate {wins / games:.0%} | "
            f"avg defeated {avg_defeated:.1f} | "
            f"min {min(defeated_results)} max {max(defeated_results)} | "
            f"avg final HP {avg_hp:.1f}"
        )


if __name__ == "__main__":
    run_balance_test()
