# importing relevant libraries
import random

# defining a naval waters class


class Naval_Waters:
    def __init__(self):
        self.naval_grid = [["." for _ in range(10)] for _ in range(10)]

    def display_grid(self):
        print("   ", end="")
        for i in range(10):
            print(f"{i}  ", end="")
        print()

        rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
        for i in range(10):
            print(f"{rows[i]} ", end="")
            for j in range(10):
                print(f" {self.naval_grid[i][j]} ", end="")
            print()

    def display_battle_grid(self):
        print("   ", end="")
        for i in range(10):
            print(f"{i}  ", end="")
        print()

        rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
        for i in range(10):
            print(f"{rows[i]} ", end="")
            for j in range(10):
                if self.naval_grid[i][j] == 'o':
                    print(f" . ", end="")
                else:
                    print(f" {self.naval_grid[i][j]} ", end="")
            print()


class Aircraft_Carrier:
    def __init__(self):
        self.length = 5
        self.health = 5


class Destroyer:
    def __init__(self):
        self.length = 3
        self.health = 3


class Frigate:
    def __init__(self):
        self.length = 2
        self.health = 2


class Submarine:
    def __init__(self):
        self.length = 4
        self.health = 4


# getting horizontal or vertical direction to position your navy
def get_direction():
    while True:
        direction = input(
            "Enter in which direction do you want to position your navy horizontal or vertical: ").lower()
        if direction == 'h' or direction == 'v':
            return direction
        else:
            pass


# getting position for aircraft carrier from user based on direction
def get_aircraft_carrier_position(direction, aircraft_carrier_length):
    rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
    while True:
        position = input("Enter where to position Aircraft Carrier: ")
        if len(position) != 2:
            pass
        else:
            if position[0] not in rows:
                pass
            else:
                if int(position[1]) not in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]:
                    pass
                else:
                    if direction == 'h':
                        if int(position[1]) + aircraft_carrier_length > 10:
                            pass
                        else:
                            return position
                    else:
                        if position[0] not in ['A', 'B', 'C', 'D', 'E', 'F']:
                            pass
                        else:
                            return position


# getting position for destroyer from user based on direction
def get_destroyer_position(direction, destroyer_length):
    rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
    while True:
        position = input("Enter where to position Destroyer: ")
        if len(position) != 2:
            pass
        else:
            if position[0] not in rows:
                pass
            else:
                if int(position[1]) not in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]:
                    pass
                else:
                    if direction == 'h':
                        if int(position[1]) + destroyer_length > 10:
                            pass
                        else:
                            return position
                    else:
                        if position[0] not in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']:
                            pass
                        else:
                            return position


# getting position for submarine from user based on direction
def get_submarine_position(direction, submarine_length):
    rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
    while True:
        position = input("Enter where to position Submarine: ")
        if len(position) != 2:
            pass
        else:
            if position[0] not in rows:
                pass
            else:
                if int(position[1]) not in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]:
                    pass
                else:
                    if direction == 'h':
                        if int(position[1]) + submarine_length > 10:
                            pass
                        else:
                            return position
                    else:
                        if position[0] not in ['A', 'B', 'C', 'D', 'E', 'F', 'G']:
                            pass
                        else:
                            return position


# getting position for frigate from user based on direction
def get_frigate_position(direction, frigate_length):
    rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
    while True:
        position = input("Enter where to position Frigate: ")
        if len(position) != 2:
            pass
        else:
            if position[0] not in rows:
                pass
            else:
                if int(position[1]) not in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]:
                    pass
                else:
                    if direction == 'h':
                        if int(position[1]) + frigate_length > 10:
                            pass
                        else:
                            return position
                    else:
                        if position[0] not in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']:
                            pass
                        else:
                            return position


# getting position where to attack enemy from user
def get_attack_position():
    rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
    while True:
        position = input("Enter position to where to attack: ")
        if len(position) != 2:
            pass
        else:
            if position[0] not in rows:
                pass
            else:
                if int(position[1]) not in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]:
                    pass
                else:
                    return position


def main():
    rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
    print(f"\t\t\t\t *********** Naval Battles ***********")
    player_naval_waters = Naval_Waters()
    print(f"** Player Naval Waters **")
    player_naval_waters.display_grid()

    enemy_naval_waters = Naval_Waters()
    print("** Position your Navy for Battle **")
    direction = get_direction()

    # creating aircraft carrier object
    aircraft_carrier = Aircraft_Carrier()
    aircraft_carrier_position = get_aircraft_carrier_position(direction, aircraft_carrier.length)

    # positioning player aircraft carrier
    if direction == 'h':
        for i in range(aircraft_carrier.length):
            player_naval_waters.naval_grid[rows.index(aircraft_carrier_position[0])][int(
                aircraft_carrier_position[1]) + i] = 'o'
    else:
        for i in range(rows.index(aircraft_carrier_position[0]),  rows.index(aircraft_carrier_position[0]) + aircraft_carrier.length):
            player_naval_waters.naval_grid[rows.index(
                rows[i])][int(aircraft_carrier_position[1])] = 'o'

    # creating destroyer object
    destroyer = Destroyer()
    destroyer_position = get_destroyer_position(direction, destroyer.length)

    # positioning player destroyer
    if direction == 'h':
        for i in range(destroyer.length):
            player_naval_waters.naval_grid[rows.index(
                destroyer_position[0])][int(destroyer_position[1]) + i] = 'o'
    else:
        for i in range(rows.index(destroyer_position[0]),  rows.index(destroyer_position[0]) + destroyer.length):
            player_naval_waters.naval_grid[rows.index(rows[i])][int(destroyer_position[1])] = 'o'

    # creating submarine object
    submarine = Submarine()
    submarine_position = get_submarine_position(direction, submarine.length)

    # positioning player submarine
    if direction == 'h':
        for i in range(submarine.length):
            player_naval_waters.naval_grid[rows.index(
                submarine_position[0])][int(submarine_position[1]) + i] = 'o'
    else:
        for i in range(rows.index(submarine_position[0]),  rows.index(submarine_position[0]) + submarine.length):
            player_naval_waters.naval_grid[rows.index(rows[i])][int(submarine_position[1])] = 'o'

    # creating frigate object
    frigate = Frigate()
    frigate_position = get_frigate_position(direction, frigate.length)

    # positioning player frigate
    if direction == 'h':
        for i in range(frigate.length):
            player_naval_waters.naval_grid[rows.index(
                frigate_position[0])][int(frigate_position[1]) + i] = 'o'
    else:
        for i in range(rows.index(frigate_position[0]),  rows.index(frigate_position[0]) + frigate.length):
            player_naval_waters.naval_grid[rows.index(rows[i])][int(frigate_position[1])] = 'o'

    # chosing enemy direction
    enemy_direction = random.choice(['h', 'v'])

    # positioning enemy aircraft carrier
    if enemy_direction == 'h':
        row = random.choice(rows)
        col = random.randint(0, 5)
        for i in range(aircraft_carrier.length):
            enemy_naval_waters.naval_grid[rows.index(row)][col + i] = 'o'
    else:
        row = random.choice(['A', 'B', 'C', 'D', 'E', 'F'])
        col = random.randint(0, 9)
        for i in range(rows.index(row), rows.index(row) + aircraft_carrier.length):
            enemy_naval_waters.naval_grid[rows.index(rows[i])][col] = 'o'

    # positioning enemy destroyer
    if enemy_direction == 'h':
        row = random.choice(rows)
        col = random.randint(0, 7)
        for i in range(destroyer.length):
            enemy_naval_waters.naval_grid[rows.index(row)][col + i] = 'o'
    else:
        row = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'])
        col = random.randint(0, 9)
        for i in range(rows.index(row), rows.index(row) + destroyer.length):
            enemy_naval_waters.naval_grid[rows.index(rows[i])][col] = 'o'

    # positioning enemy submarine
    if enemy_direction == 'h':
        row = random.choice(rows)
        col = random.randint(0, 6)
        for i in range(submarine.length):
            enemy_naval_waters.naval_grid[rows.index(row)][col + i] = 'o'
    else:
        row = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G'])
        col = random.randint(0, 9)
        for i in range(rows.index(row), rows.index(row) + submarine.length):
            enemy_naval_waters.naval_grid[rows.index(rows[i])][col] = 'o'

    # positioning enemy frigate
    if enemy_direction == 'h':
        row = random.choice(rows)
        col = random.randint(0, 8)
        for i in range(frigate.length):
            enemy_naval_waters.naval_grid[rows.index(row)][col + i] = 'o'
    else:
        row = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I'])
        col = random.randint(0, 9)
        for i in range(rows.index(row), rows.index(row) + frigate.length):
            enemy_naval_waters.naval_grid[rows.index(rows[i])][col] = 'o'

    print("** Player Naval Waters **")
    player_naval_waters.display_grid()
    print("** Enemy Naval Waters **")
    enemy_naval_waters.display_grid()

    battle_begin = input("Enter y to start naval battle: ")
    if battle_begin == 'y':
        print("Enemy has started attack in your naval waters !!")
        missile_count = 20
        enemy_missile_count = 20
        total_health = aircraft_carrier.health + destroyer.health + submarine.health + frigate.health
        enemy_total_health = aircraft_carrier.health + destroyer.health + submarine.health + frigate.health

        for i in range(20):
            row = random.choice(rows)
            col = random.randint(0, 9)
            if player_naval_waters.naval_grid[rows.index(row)][col] == 'o':
                player_naval_waters.naval_grid[rows.index(row)][col] = 'x'
                print(f"Your Navy was Hit !!")
                enemy_missile_count = enemy_missile_count - 1
                total_health = total_health - 1
            else:
                player_naval_waters.naval_grid[rows.index(row)][col] = '#'
                print("Enemy missed !!")
                enemy_missile_count = enemy_missile_count - 1

            print("** Player Naval Waters **")
            player_naval_waters.display_grid()

            if total_health == 0:
                print("Enemy Destroyed your Navy")
                print("You Lose !!")
                break

            print("** Enemy Naval Waters **")
            enemy_naval_waters.display_battle_grid()

            print(f"Missile's Left: {missile_count}")
            print(f"Navy Fleet Health: {total_health}")
            attack_position = get_attack_position()

            if enemy_naval_waters.naval_grid[rows.index(attack_position[0])][int(attack_position[1])] == 'o':
                enemy_naval_waters.naval_grid[rows.index(
                    attack_position[0])][int(attack_position[1])] = 'x'
                enemy_naval_waters.display_battle_grid()
                print(f":) Direct Hit !!")
                missile_count = missile_count - 1
                enemy_total_health = enemy_total_health - 1
            else:
                enemy_naval_waters.naval_grid[rows.index(
                    attack_position[0])][int(attack_position[1])] = '#'
                enemy_naval_waters.display_battle_grid()
                print(f":( You Missed !!")
                missile_count = missile_count - 1

            if enemy_total_health == 0:
                print("Enemy Naval Fleet Destroyed !!")
                print("You Win !!")
                break

    print("Game Over !!")
    print("Navy out of Ammunation")


if __name__ == "__main__":
    main()
