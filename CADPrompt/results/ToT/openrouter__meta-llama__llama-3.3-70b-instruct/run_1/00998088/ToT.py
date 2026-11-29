# Import the necessary libraries
from cadquery import cq

# Define the dimensions
length = 1.5
width = 0.413793
height = 0.031034
small_length = (length - 1.28276) / 2
small_width = width - 0.31034
fillet_radius = 0.025

# Create a sketch of the main rectangle
main_rect = cq.Workplane("XY").rect(length, width).extrude(height)

# Create sketches of the small rectangles with rounded edges
small_rect1 = (cq.Workplane("XY")
                  .rect(small_length, small_width)
                  .extrude(-height)
                  .fillet(fillet_radius))
small_rect2 = (cq.Workplane("XY")
                  .rect(small_length, small_width)
                  .extrude(-height)
                  .fillet(fillet_radius))

# Position the small rectangles symmetrically
small_rect1 = small_rect1.translate((length / 2 - small_length / 2, width / 2 - small_width / 2, 0))
small_rect2 = small_rect2.translate((-length / 2 + small_length / 2, width / 2 - small_width / 2, 0))

# Combine the main rectangle and the small rectangles
result = main_rect.cut(small_rect1).cut(small_rect2)

# Export the result as an STL file
result.val().exportStl("ToT.stl")