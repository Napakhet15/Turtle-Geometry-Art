# Turtle Geometry Art (OOP Version)

# Project Overview
This project demonstrates the use of Object-Oriented Programming (OOP) in Python  
to generate geometric art using the **turtle** graphics library.  
The system uses object-oriented classes to create different shapes ,  
apply random styles, shrink shapes, and draw multiple artistic patterns.

Users can choose an art style from **1 to 9**, each producing a unique visual pattern.

# Project Structure
turtle-geometry-art/
│
├── README.md               # This file
│
├── turtlee.py              # Main OOP-based turtle drawing program


# Design Overview

## 1. Polygon Class  
The base class for all shapes.  
Responsibilities:  
- `draw()` : draws a polygon with a chosen number of sides  
- `shrink()` : reduces the size while keeping the center aligned  
- Randomized properties: size, angle, color, position, border thickness  

## 2. Triangle / Square / Pentagon  
Child classes that inherit from Polygon:  
- Triangle → 3 sides  
- Square → 4 sides  
- Pentagon → 5 sides  


## 3. Drawing Class  
Controls the drawing mode selected by the user.  
- `draw_choice()` : handles art styles 1–9  
- Each style defines different behavior

# Features
1. Randomized geometry (color, rotation, position, size)  
2. Three built-in shapes  

# How to Run
1. Install Python 3.x  
2. Open Terminal / Command Prompt  
3. Navigate to the project folder  
4. Run:
    Enter a number **1–9** to choose the art style