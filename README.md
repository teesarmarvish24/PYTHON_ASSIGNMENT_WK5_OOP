# PYTHON_ASSIGNMENT_WK5_OOP

This is for the plp academy assignment for the python module

Instructor's description

Assignment 1: Design Your Own Class! 🏗️

Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
Add attributes and methods to bring the class to life!
Use constructors to initialize each object with unique values.
Add an inheritance layer to explore polymorphism or encapsulation.

Activity 2: Polymorphism Challenge! 🎭

Create a program that includes animals or vehicles with the same action (like move()). However, make each class define move() differently (for example, Car.move() prints "Driving" 🚗, while Plane.move() prints "Flying" ✈️)

CODE BREAKDOWN:
Python OOP Assignment: Books and Vehicles

This project is a Python script that demonstrates core Object-Oriented Programming (OOP) concepts, including Classes, Objects, Inheritance, and Polymorphism, as part of a two-part assignment.

🚀 Concepts Covered

Classes: Blueprints for creating objects (e.g., Book, Vehicle).
Objects: Specific instances created from a class (e.g., moby_dick, my_car).

Inheritance: How a child class (e.g., ComicBook) can "inherit" all attributes and methods from a parent class (e.g., Book).

Polymorphism: (From Greek, "many forms") The ability for objects of different classes to respond to the exact same method call (e.g., .show_details() or .move()) in their own unique way.

📂 File Structure
oop_assignment.py: The main Python script containing all the code.

README.md: This documentation file.
📚 Assignment 1: Book & ComicBook Class

This part of the script demonstrates Inheritance and Polymorphism.

Book (Parent Class): A simple class with a title, author, page_count, and a show_details() method.

ComicBook (Child Class):

. It inherits from Book using class ComicBook(Book):.
. It uses super().**init**(...) to call the parent's constructor and set the inherited attributes.
. It adds its own new attributes: artist and series.

. It overrides the show_details() method to provide its own, more specific printout. This is a form of polymorphism.

. It adds a new method, read_excerpt(), which the Book class does not have.

Example
When we call the .show_details() method:

A Book object prints: Title: Moby Dick, Author: Herman Melville, Pages: 585

A ComicBook object prints a multi-line, formatted summary including the artist and series.

This shows two objects responding to the same method call differently.

🎭 Assignment 2: Vehicle Polymorphism Challenge

This part is a classic demonstration of Polymorphism using an Abstract Base Class.

Vehicle (Abstract Parent Class):

This class is an "Abstract Base Class" (ABC), which acts as a "contract" or "ruleset".

It defines an @abstractmethod called move(). This forces any child class that inherits from Vehicle to create its own move() method.

Car, Plane, Boat (Child Classes):

Each class inherits from Vehicle.

Each class provides its own unique implementation of the move() method, as required by the abstract parent.

Car.move() prints "Driving... 🚗"

Plane.move() prints "Flying... ✈️"

Boat.move() prints "Sailing... ⛵"

The Polymorphism Loop
The main demonstration happens when we put all these different objects into a single list and loop through them:

vehicle_fleet = [my_car, my_plane, my_boat]

for vehicle in vehicle_fleet: # We call the _same method_ on every object
vehicle.move()

Even though the code just says vehicle.move(), Python is smart enough to run the correct version (Driving, Flying, or Sailing) depending on which class the vehicle object belongs to.

🏃 How to Run the Program

Make sure you have Python 3 installed.

Save the code as oop_assignment.py.

Open your terminal or command prompt.

Navigate to the directory where you saved the file.

Run the script:

python oop_assignment.py

Expected Output

--- Assignment 1: Book / ComicBook Class ---
Book 'Moby Dick' was created.
Book 'Batman: Year One' was created.
ComicBook 'Batman: Year One' from the Batman series has arrived!

--- Book Details (Polymorphism) ---
Title: Moby Dick, Author: Herman Melville, Pages: 585

Series: Batman, Title: Batman: Year One
Written by: Frank Miller, Illustrated by: David Mazzucchelli
Pages: 144

--- Specific Methods ---
Reading Batman: Year One... 'KAPOW!' 'BAM!'

--- Assignment 2: Vehicle Polymorphism ---

--- The Fleet is Moving! ---
The Honda Civic is Driving... 🚗
The Boeing 747 is Flying... ✈️
The Speedboat is Sailing... ⛵
