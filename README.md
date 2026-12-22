# Tiny Battle

A terminal turn-based battle game. Fight through 15 encounters, learn skills after each victory, and defeat the Ancient Dragon to win.

## Run the game

```powershell
python main.py
```

## Run the balance simulator

```powershell
python test_balance.py
```

The simulator plays full campaigns with a few simple strategies and reports win rate, average enemies defeated, and final HP.

## How to play

Each turn you can:

- Attack
- Heavy attack
- Thunder Strike, if you learn it
- Block
- Heal
- Activate Divine Shield, if you have it

Defeat an enemy to earn a skill choice. After 15 victories you face the Ancient Dragon. Beat it to win, then choose whether to play again.

## Tips

- Block or Divine Shield charged enemy attacks.
- Heal before HP gets critical.
- Heavy attacks hit harder but can miss.
- Watch enemy status: blocking, charging, poisoned, burning, and stunned are shown in the HUD.
