import cadquery as cq
from cadquery import Workplane
import numpy as np

# Define the diameters of the circles
large_diameter = 0.485133
small_diameter = 0.157385

# Calculate the radii of the circles
large_radius = large_diameter / 2
small_radius = small_diameter / 2

# Calculate the distance between the centers of the circles
total_length = 0.993343
distance_between_circles = total_length - large_radius - small_radius

# Create the Workplane
wp = Workplane('XY')

# Create the large circle
large_circle = wp.circle(large_radius).close()

# Create the small circle, positioned at the calculated distance from the large circle
small_circle = (Workplane('XY').circle(small_radius).close()).translate((distance_between_circles, 0))

# Combine the circles to form the 2D shape
shape_2d = large_circle.union(small_circle)

# Extrude the 2D shape to create the 3D object
result = shape_2d.extrude(0.243343)

# Export the final solid as an STL file
result.val().exportStl("MCTS_with_Const.stl")