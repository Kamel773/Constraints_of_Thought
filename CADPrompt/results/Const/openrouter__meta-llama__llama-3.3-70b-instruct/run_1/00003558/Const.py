# Import the necessary library
from cadquery import cq

# Define the dimensions of the rectangular prism
length = 0.59437
width = 0.44577
height = 0.37148

# Create a rectangular prism base with specified dimensions
rectangular_prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Save the output with .val().exportStl("Const.stl")
rectangular_prism.val().exportStl("Const.stl")