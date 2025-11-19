# Naval Battles
![Screenshot of the running program](python_project/images/NavalGame2.png)

# Video URL of Project Display
A short video to display the program running and accessing it's functionalities, all of them one by one, Along with the user details and GitHub Id, Date and Place [CS50P Naval Battles Project](https://youtu.be/2HEorl2OjMw)

# Description of Project
This is a command line program to create a mini-game replicating a naval battle between the user and the computer as both the player and the computer each get a grid representing a naval area to place their respective naval vessels in the grid and both getting 20 chances to take out each other's fleet by entering positions to attack the other within their grid in python programming language for practice, real-world usage and implementation of theoritical knowledge into practical implications, using Object Oriented Programming Concepts.


# Functionalities of the Game
The Project defines a 10 x 10 grid for the user and the computer for the game, after that the user is prompted to enter the direction in which they want to place their navy for the battle replication and the further prompted for position for cells on the grid to place the navy.
Next the user is prompted to start the game, when inputted positively the computer starts the attack on the user grid and gets 20 chances and so does the user to do the same. It's a game of high IQ to spot enemy naval vessels within the grid within 20 opportunities, whichever the user or computer is successful in finding the correct positions of the enemy's naval fleet to attack wins and the game ends or if neither is able to do so within 20 guesses then also the game ends.


# Functions defined in the Project
## get_direction
A user defined function to get the direction in which direction to place your naval vessels for the battle game from the user as just a single character and keeps asking the user for it untill the user enters the direction correctly.

## get_aircraft_carrier_position
A user defined function to get the cell poistion as to where to start placing the aircraft carrier within the grid for the game based on the direction and the aircraft's length taking the length and direction as parameters in the function from the user and keeps asking the user for it untill the user enters the position correctly.

## get_destroyer_position
A user defined function to get the cell poistion as to where to start placing the destroyer within the grid for the game based on the direction and the destroyer's length taking the length and direction as parameters in the function from the user and keeps asking the user for it untill the user enters the position correctly.

## get_submarine_position
A user defined function to get the cell poistion as to where to start placing the submarine within the grid for the game based on the direction and the submarine's length taking the length and direction as parameters in the function from the user and keeps asking the user for it untill the user enters the position correctly.

## get_frigate_position
A user defined function to get the cell poistion as to where to start placing the frigate within the grid for the game based on the direction and the frigate's length taking the length and direction as parameters in the function from the user and keeps asking the user for it untill the user enters the position correctly.


# Classes defined in the Project
## Naval Waters
User defined class to representing a 10 x 10 grid representing an area at sea for naval battles with naval ships, where each cell represents a real position at sea. It also consists of user defined functions to display the grid in the terminal for the game, and another function to display the same grid representing the enemy naval area for the game to be played by the user.

## Aircraft_Carrier
User defined class to replicate a real life aircraft carrier of navy at sea with attributes of length of the aircraft carrier and it's health points for the naval vessel equivalent to it's length.

## Destroyer
User defined class to replicate a real life destroyer of navy at sea with attributes of length of the destroyer and it's health points for the naval vessel equivalent to it's length.

## Submarine
User defined class to replicate a real life submarine of navy under waters with attributes of length of the submarine and it's health points for the naval vessel equivalent to it's length.

## Frigate
User defined class to replicate a real life frigate of navy at sea with attributes of length of the frigate and it's health points for the naval vessel equivalent to it's length.


# Libraries imported for the Project
1. random library - Used to generate random numbers and randomly select horizontal or vertical direction.
2. pytest - Used to test project functions.
3. unittest.mock - Library to use the patch function to test functions in the project which take user input and return something.
