import cadquery as cq
from cadquery import selectors

# Define the diameters and total length
large_diameter = 0.485133
small_diameter = 0.157385
total_length = 0.993343

# Calculate the radii
large_radius = large_diameter / 2
small_radius = small_diameter / 2

# Calculate the distance between the centers of the circles
distance_between_circles = total_length - large_radius - small_radius

# Create the Workplane
wp = cq.Workplane('XY')

# Create the two circles
large_circle = wp.circle(large_radius).extrude(0.1)
small_circle = wp.circle(small_radius).translate((distance_between_circles, 0)).extrude(0.1)

# Connect the two circles with two lines that are tangent to both circles
shape = large_circle.union(small_circle)

# Create the lines
lines = (wp.moveTo(distance_between_circles / 2, large_radius)
         .lineTo(distance_between_circles, large_radius - small_radius)
         .lineTo(distance_between_circles, -large_radius + small_radius)
         .close())

# Add the lines to the shape
shape = shape.union(lines.extrude(0.1))

# Extrude the shape
result = shape

# Export the final solid
result.val().exportStl("MCTS_with_Const.stl")