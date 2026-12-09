# Choose Your Own Adventure Python Game

#### Interactive app: https://choose-your-adventure-python-game.ai.studio
#### Team: Frances Tait, Damian Knox, Diego Jose Ferreira Scotti — COMP 1110, Fall 2026
#### Repository: https://github.com/DAMIANknoxdk/Group-final-1110/blob/main/Choose_Your_Adventure.py

## Description
What the project does, and for whom. Several paragraphs.

Our project is a Python-based, text-driven Choose Your Own Adventure game that allows players to experience an interactive fantasy adventure. At the beginning of the game, players are introduced to three different characters: a dwarf riding a goat, a wizard raccoon, and a frog. Each character has their own unique storyline, challenges, and possible endings. Players select their character and progress through the adventure by making decisions that influence how their story unfolds.

Throughout the game, players encounter a variety of challenges, including riddles, puzzles, magical duels, potion-making challenges, and battles against enemies. Each challenge requires the player to interact with the program by entering choices or solving problems. Some challenges rely on the player's knowledge and problem-solving skills, while others incorporate randomized outcomes to make gameplay less predictable. Depending on the decisions players make and their success in overcoming challenges, they may reach different endings, including both victories and game-over scenarios.

The project is intended for people who enjoy fantasy, interactive storytelling, and decision-based games. It is particularly suited to casual gamers and individuals looking for a simple, accessible gaming experience that does not require advanced gaming equipment or technical knowledge. Since the game is entirely text-based, players only need a computer that can run Python to play.

Our game provides entertainment, encourages players to think critically, and consider the consequences of their decisions. Its different characters and storylines also encourage replayability, as players can run the game again to explore the other characters and experience different adventures. Overall, the goal of the project was to create an entertaining and engaging experience that combines creative storytelling with fundamental programming concepts.

## The files
Choose_Your_Adventure.py — what main() does, and what each of your functions is for.

- The main() function asks the user what character they want to play with in the game, and the story proceeds from there. Depending which character they pick, the main() function will call the functions of the chosen story.
- The f3_guess_the_code function is designed to have the user guess the answer to a riddle. The riddle is the secret word that the user has five chances to guess or else the loop breaks. If the user guesses correctly, the story progresses.
- The f4a_shift_letter function shifts a lowercase letter forward in the alphabet by a specified number of positions. If the character is not a lowercase letter, it is returned unchanged.
- The f4b_encode function loops through every character in a message and shifts each letter forward by a specified number of positions using the f4a_shift_letter function to encode a message. The function converts the message to lowercase before encoding and non-letter characters remain unchanged.
- The f4c_decode_the_message function uses the f4b_encode function with a negative shift to reverse the original encoding. It shifts every letter backwards in the alphabet by a specified number of positions.
- The f5_sword_shield_spell function is designed to have the user play a rock/paper/scissors style game against an opponent that randomly chooses one of the three moves. The function compares the user's move with the opponent's and returns the result of the game.
- The dwarf_on_a_goat function controls the dwarf's storyline. If the user selects the dwarf as their player, The main() function calls this function to begin the dwarf's adventure.
- The f6_combat_system function allows the Wizard Raccoon to fight the Magical Guardian using a rock-paper-scissors style combat system with three different elemental attacks.
- The f7_potion_challenge function challenges the user to mix three magical ingredients in the correct order to create a potion, with a limited number of attempts.
- The f8_final_battle_wr function creates a turn-based battle against the Dark Wizard, where the player can use different spells, healing, shields, and buffs to defeat the enemy.
- wizard_raccoon function controls the Wizard Raccoon's entire storyline, connecting all challenges and determining whether the player wins or loses the adventure.
- The f9_random_attack function randomizes attack values within a given range for the following function. Also calculates the damage dealt by an attack by subtracting the defender's armor from the attacker's power. The damage cannot be lower than zero.
- The f10_salamander_knight_battle function has the user deal a random amount of damage to the adversary, and the adversary to do the same, resulting in win, defeat or draw.
- The f11_death_paper_scissors function has the user input rock, paper or scissors, while the opponent has the option death, rock, paper or scissors on a randomizer. If the opponent uses death, the user dies instantly. Otherwise, the regular rules of rock, paper, scissors apply.
- The frog() function controls the Frog's storyline. It connects the Salamander Knight battle and the Salamander King challenge, determining whether the player continues or loses the adventure.

  

test_Choose_Your_Adventure.py — what each test checks.

- The test_f3_guess_the_code asserts that correctly guessing the secret word will return True.
- The test_f4a_shift_letter asserts that the shift correctly traverses the alphabet in both directions.
- The test_f4b_encode asserts that the loop correctly runs through each character and traverses the alphabet in both directions.
- The test_f4c_decode_the_message asserts that the loop correctly reverses the encode function using a negative shift and traverses the alphabet in both directions.
- The test_f5_sword_shield_spell asserts that all three player moves return an expected outcome and the function doesn't return an unexpected value.
- The test_f6_combat_system checks that the combat_system function exists and is callable.
- The test_f7_potion_challenge checks that the potion_challenge function exists and is callable.
- The test_f8_final_battle_wr checks that the final battle function exists and is callable.
- The test_wizard_raccoon checks that the main Wizard Raccoon storyline function exists and is callable.
- The test_f9_random_attack tests what happens if the damage is less than the defenders armor or equal to the opponents armor.
- The test_f10_salamander_knight_battle checks that the Salamander Knight battle function exists and is callable.
- The test_f11_death_paper_scissors checks that the Salamander King challenge function exists and is callable.
- The test_main function checks whether main exists and is a callable function.
- The test_dwarf_on_a_goat function checks that the Dwarf storyline function exists and is callable.
- The test_frog checks that the Frog storyline function exists and is callable.
requirements.txt — which libraries, and why you need them.

data/ — what is in it and where it came from.

## Design decisions
Why a dictionary here, why a list there, what you tried first and abandoned.
This is the section I read most closely. Explain your reasoning, not just your
structure.

At first we had tried writing each character's story as a part of the main() function, but this made it very long and difficult to edit and navigate. Instead, we made each character's story into an individual function that is called by the main() function when the user selects their character. This made it much easier to make changes to the individual storylines without altering the entire main() function.

For the guess_the_code function, I used a while loop to give the player multiple chances to guess the correct answer to the goblin's riddle. I also used a counter to keep track of how many incorrect guesses the player had made. I chose this approach because I wanted the player to have five attempts rather than only one. I used return True and return False to communicate whether the player succeeded or failed, which allows the main storyline to decide whether the adventure should continue or end.

For the shift_letter and encode functions, I decided to separate the encoding process into two functions to make the code easier to organize and reuse. The f4a_shift_letter() function handles shifting one individual letter, while f4b_encode() loops through the entire message and applies that function to each character. I used a string containing the alphabet rather than creating a dictionary to connect each letter to its position. This allowed me to use the ord() function and modulo (%) to calculate the new letter. I chose this approach because it was simpler than manually creating a dictionary of letter positions.

For the sword_shield_spell function, I used a list containing the three possible moves (sword, shield, and spell) with random.choice() to select the bandit's move. I chose a list because I needed to store a small collection of possible choices that the computer could randomly select from. I then used conditional statements to compare the player's move with the bandit's move and determine whether the player won, lost, or tied. I also used return values so that the storyline could respond differently depending on the outcome.

For the combat_system function, I decided to use an elemental combat system where the player chooses between three different attacks. I used conditional statements to compare the player's choice with the Guardian's move and determine whether the player wins or loses. I chose the system because it makes the challenge interactive while keeping the rules simple.

For the potion_challenge function, I used a specific sequence of three ingredients that the player must select in the correct order. I included a limited number of attempts to make the challenge more difficult. I used a counter to track the attempts and return True or False depending on whether the player successfully creates the potion.

For the final_battle_wr against the Dark Wizard, I decided to use a turn-based combat system. The player can choose between different actions, including attacking, healing, and using defensive abilities. I also included enemy actions and health points to make the battle more dynamic. I chose this approach because it creates a different combat experience from the combat_system function.

For f10_salamander_knight_battle the function starts by using random.randint on a scale to increase the chances of the user winning. The scale for the user goes from 1-10 while the salamander knight scale goes from 6-10. the armor levels are pre set, also to increase the odds of the user winning. Initially, I tried to include f9_random_attack in this function, but that was not working so instead f10 calls f9 to use the randomizer. Frog damage is calculated by subtracting attack power by armor level and the reverse is done for the salamander knight. The three different return statements (True, False and "draw") are used by frog() storyline to determine whether the player continues, loses, or has to repeat the battle. 

For f11_death_paper_scissors uses a while loop. This is necessary for the function to work as the possibility of a draw is likely. To make the story more interactive, the user must choose an input of rock, paper or scissors. The opponent (the Salamander King) also has the options plus a death option, which instantly kills the user (I thought it would make the game more interesting, and its kind of funny). The opponents options are in a list, random.choice is used so that there is a 25% chance of any option being called. False is returned any time the user loses any traditional ways in a game of rock paper scissors, and whenever the opponent uses the special death function. True is called whenever the user wins. No return is used when there is a draw so that the user can try again.

## How to run it
pip install -r requirements.txt --
NOT APPLICABLE: our code only imports RANDOM, which is already included in Python.

The game requires Python 3. No additional libraries are required to play the game.

Run the following command in your terminal:
python Choose_Your_Adventure.py

## How to run the tests

Pytest is required to run the tests.

Run the following command in your terminal:
pytest test_Choose_Your_Adventure.py

## Known limitations
What it does not handle yet. Saying so scores better than staying quiet about it.

There are some input sensitivities. Some inputs require specific formatting. For example, certain choices must be entered as numbers or exact words. Unexpected inputs may cause problems if they are not properly validated. Some inputs can cause errors if the player enters numbers instead of letters as instructed or vice versa.

There is not currently a system for restarting the entire adventure after a game over. The game also has limited replayability as the available paths and outcomes are predetermined. Players also cannot save their progress and return to the game later as there is not currently any save functionality.

Some of the games rely on Python's RANDOM module. So there are random outcomes. This means players may win or lose based on random chance rather than entirely on their own decisions.

## Individual contributions: Name — which functions they wrote.

Frances:
- main()
- f3_guess_the_code()
- f4a_shift_letter()
- f4b_encode()
- f4c_decode_the_message()
- f5_sword_shield_spell()
- dwarf_on_a_goat()

Diego:
- f6_combat_system()
- f7_potion_challenge()
- f8_final_battle_wr()
- wizard_raccoon()

Damian:
- frog()
- f9_random_attack()
- f10_salamander_knight_battle()
- f11_death_paper_scissors()
  
## Sources
Any external code, tutorial, or documentation you drew on, and where it is used.
COMP 1110 Course Website was used as a reference for ideas and guidance when developing the Python code.
