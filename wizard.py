import random

# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  
        self.block_next_attack = False
        self.evade_next_attack = False

# Method to take damage, considering block and evade mechanics
    def take_damage(self, damage):
        # Check for evade first.
        if self.evade_next_attack:
            print(f"{self.name} evaded the attack!")
            self.evade_next_attack = False
            return
        # Check for block next.
        if self.block_next_attack:
            print(f"{self.name} blocked the attack!")
            self.block_next_attack = False
            return
        # If neither block nor evade, take damage as normal.
        self.health -= damage
        if self.health < 0:
            self.health = 0

# Method to perform an attack on an opponent   
    def attack(self, opponent):
        damage = random.randint(self.attack_power -5, self.attack_power +5)
        opponent.take_damage(damage)
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

# Method to heal the character
    def heal(self):
        heal_amount = random.randint(15, 25)
        old_health = self.health
        self.health += heal_amount
 # Ensure health does not exceed max health after healing
        if self.health > self.max_health:
            self.health = self.max_health
            heal_amount = self.max_health - old_health
        print(f"{self.name} heals by {heal_amount} health! Current health: {self.health} ")

# Method to display current stats of the character
    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)
# Special ability for Warrior - Fire Blade, which does more damage than a regular attack
    def fire_blade(self, opponent):
        damage = random.randint(self.attack_power + 5, self.attack_power + 10)
        opponent.take_damage(damage)
        if opponent.health < 0:
            opponent.health = 0
        print(f"{self.name} used fire blade on {opponent.name} for {damage} damage!")
 # Special ability for Warrior - Battle Cry, which increases the Warrior's attack power for the next attack
    def battle_cry(self):
        self.attack_power += 5
        print(f"{self.name} lets out a battle cry, increasing attack power to {self.attack_power} for the next attack!")

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)
 # Special ability for Mage - Dragonsbreath, which does more damage than a regular attack
    def dragonsbreath(self, opponent):
        damage = random.randint(self.attack_power + 5, self.attack_power + 10)
        opponent.take_damage(damage)
        if opponent.health < 0:
            opponent.health = 0
        print(f"{self.name} casts Dragonsbreath on {opponent.name} for {damage} damage! ")
 # Special ability for Mage - Fire Shield, which allows the Mage to block the next attack completely
    def fire_shield(self):
        self.block_next_attack = True
        print(f"{self.name} raises a fire shield and will block the next attack!")

    



# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)
# Special ability for Evil Wizard - Regenerate, which allows the wizard to heal a small amount of health each turn
    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

# Create Archer class
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=20)
# Special ability for Archer - Quick Shot, which allows the archer to attack twice in one turn, but with slightly less damage than a regular attack
    def quick_shot(self, opponent):
        # Calculate damage for the first shot
        damage1 = random.randint(10, 15)
        # Calculate damage for the second shot
        damage2 = random.randint(10, 15)
    # Perform the first attack
        opponent.take_damage(damage1)
        print(f"{self.name} performed Quick Shot on {opponent.name} for {damage1} damage")
    # Check if the opponent is still alive before performing the second attack
        if opponent.health > 0:
            opponent.take_damage(damage2)
            print(f"{self.name} performed second Quick Shot on {opponent.name} for {damage2} damage")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
# Special ability for Archer - Evade, which allows the archer to evade the next attack
    def evade(self):
        self.evade_next_attack = True
        print(f"{self.name} prepares to evade the next attack!")   

# Create Paladin class 
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=10)
 # Special ability for Paladin - Divine Smite, which does a powerful attack that does more damage than a regular attack, but has a cooldown of 3 turns
    def divine_smite(self, opponent):
        damage = random.randint(self.attack_power + 10, self.attack_power + 20)
        opponent.take_damage(damage)
        if opponent.health < 0:
            opponent.health = 0
        print(f"{self.name} casts Divine Smite on {opponent.name} for {damage} damage!")
# Special ability for Paladin - Holy Shield, which allows the Paladin to block the next attack completely
    def holy_shield(self):
        self.block_next_attack = True
        print(f"{self.name} raises a holy shield and will block the next attack!")

# Function to create a character based on user input
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer") 
    print("4. Paladin")  

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")
# Return the appropriate character class based on the user's choice, defaulting to Warrior if the input is invalid
    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    # If the user enters an invalid choice, print a message and default to creating a Warrior character
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)
    
# Function to use the special ability of the player's character based on their class
def use_special_ability(player, wizard):
# Check the type of the player's character and present the appropriate special ability options, allowing the player to choose which one to use
    if isinstance(player, Warrior):
        print("Choose a special ability:")
        print("1. Fire Blade")
        print("2. Battle Cry")
        ability_choice = input("Enter the number of your special ability choice: ")
        if ability_choice == '1':
            player.fire_blade(wizard)
        elif ability_choice == '2':
            player.battle_cry(wizard)
        else:
            print("Invalid choice. No special ability used.")
# Check if the player's character is a Mage and present the appropriate special ability options, allowing the player to choose which one to use
    elif isinstance(player, Mage):
        print("Choose a special ability:")
        print("1. Dragonsbreath")
        print("2. Fire Shield")
        ability_choice = input("Enter the number of your special ability choice: ")
        if ability_choice == '1':
            player.dragonsbreath(wizard)
        elif ability_choice == '2':
            player.fire_shield()
        else:
            print("Invalid choice. No special ability used.")
# Check if the player's character is an Archer and present the appropriate special ability options, allowing the player to choose which one to use
    elif isinstance(player, Archer):
        print("Choose a special ability:")
        print("1. Quick Shot")
        print("2. Evade")
        ability_choice = input("Enter the number of your special ability choice: ")
        if ability_choice == '1':
            player.quick_shot(wizard)
        elif ability_choice == '2':
            player.evade()
        else:
            print("Invalid choice. No special ability used.")

# Check if the player's character is a Paladin and present the appropriate special ability options, allowing the player to choose which one to use
    elif isinstance(player, Paladin):
        print("Choose a special ability:")
        print("1. Divine Smite")
        print("2. Holy Shield")
        ability_choice = input("Enter the number of your special ability choice: ")
        if ability_choice == '1':
            player.divine_smite(wizard)
        elif ability_choice == '2':
            player.holy_shield()
        else:
            print("Invalid choice. No special ability used.")

# Function to handle the battle between the player and the Evil Wizard, allowing the player to choose actions each turn and the wizard to attack and regenerate health
def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            use_special_ability(player, wizard)
        elif choice == '3':
            player.heal()
        elif choice == '4':
            player.display_stats()
            wizard.display_stats()
        else:
            print("Invalid choice. Try again.")

        if wizard.health > 0:
            wizard.regenerate()
            wizard.attack(player)

        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            break

    if wizard.health <= 0:
        print(f"{wizard.name} has been defeated by {player.name}!")

def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()