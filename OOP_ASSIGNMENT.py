"""
This file contains the Python code for the OOP assignment.
It includes solutions for both Activity 1 (Book/ComicBook Class)
and Activity 2 (Polymorphism Challenge).
"""

# Used in Activity 2 for creating an "abstract" parent class
from abc import ABC, abstractmethod


# --- Assignment 1: Design Your Own Class! 🏗️ ---
print("--- Assignment 1: Book / ComicBook Class ---")

class Book:
    """
    This is the PARENT class. It represents a general book.
    It has the basic attributes and methods that all books share.
    """
    def __init__(self, title, author, page_count):
        # ATTRIBUTES: Data that the object holds
        self.title = title
        self.author = author
        self.page_count = page_count
        print(f"Book '{self.title}' was created.")

    # METHOD: A behavior or action the object can perform
    def show_details(self):
        """A general details printout for a normal book."""
        print(f"Title: {self.title}, Author: {self.author}, Pages: {self.page_count}")
class ComicBook(Book):
    """
    This is the CHILD class. It uses INHERITANCE to get all the
    attributes and methods from the 'Book' class.
    
    A ComicBook "is-a" Book, but with extra attributes.
    """
    def __init__(self, title, author, page_count, artist, series):
        # Call the PARENT's constructor (__) to set up title, author, and page_count
        super().__init__(title, author, page_count)
        
        # Add new attributes specific to a ComicBook
        self.artist = artist
        self.series = series
        print(f"ComicBook '{self.title}' from the {self.series} series has arrived!")

    # --- POLYMORPHISM in action! ---
    # We OVERRIDE the parent's 'show_details' method.
    # It has the same name but a different implementation.
    def show_details(self):
        """A specific details printout for a ComicBook."""
        print(f"Series: {self.series}, Title: {self.title}")
        print(f"  Written by: {self.author}, Illustrated by: {self.artist}")
        print(f"  Pages: {self.page_count}")
        
    def read_excerpt(self):
        """A new method that only ComicBooks have."""
        print(f"Reading {self.title}... 'KAPOW!' 'BAM!'")


# --- Example Usage for Assignment 1 ---

# Create an object from the PARENT class
moby_dick = Book("Moby Dick", "Herman Melville", 585)

# Create an object from the CHILD class
batman_year_one = ComicBook("Batman: Year One", "Frank Miller", 144, "David Mazzucchelli", "Batman")

print("\n--- Book Details (Polymorphism) ---")

# Call the same method 'show_details()' on both objects.
# Python automatically calls the correct version for each object.

moby_dick.show_details()       # Calls Book.show_details()
print() # Add a blank line for readability
batman_year_one.show_details() # Calls ComicBook.show_details() (the overridden one)

print("\n--- Specific Methods ---")
# The 'batman_year_one' object can also use methods from its own class
batman_year_one.read_excerpt()
# The 'moby_dick' object CANNOT use this method
# moby_dick.read_excerpt() # This would cause an error!


# --- Activity 2: Polymorphism Challenge! 🎭 ---
print("\n\n--- Assignment 2: Vehicle Polymorphism ---")

class Vehicle(ABC):
    """
    This is an "Abstract Base Class" (ABC).
    It serves as a blueprint that forces all child classes
    to create their own version of the 'move' method.
    """
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def move(self):
        """
        An abstract method. It has no code here.
        Child classes MUST implement this method.
        """
        pass

# --- Child Classes ---
# Each child class inherits from Vehicle and provides its
# OWN implementation for the 'move' method.

class Car(Vehicle):
    """A Car 'is-a' Vehicle that drives."""
    def move(self):
        print(f"The {self.name} is Driving... 🚗")

class Plane(Vehicle):
    """A Plane 'is-a' Vehicle that flies."""
    def move(self):
        print(f"The {self.name} is Flying... ✈️")

class Boat(Vehicle):
    """A Boat 'is-a' Vehicle that sails."""
    def move(self):
        print(f"The {self.name} is Sailing... ⛵")


# --- Example Usage for Assignment 2 (Polymorphism) ---

# Create objects of different classes
my_car = Car("Honda Civic")
my_plane = Plane("Boeing 747")
my_boat = Boat("Speedboat")

# Put them all in the same list.
# We can do this because they are all "Vehicles".
vehicle_fleet = [my_car, my_plane, my_boat]

print("\n--- The Fleet is Moving! ---")

# Loop through the list and call the *exact same* .move() method
# on every single object.
#
# This is the core of polymorphism:
# One interface (the .move() method) triggers many different
# behaviors ("Driving", "Flying", "Sailing").

for vehicle in vehicle_fleet:
    vehicle.move()


