# Import the necessary library
from cadquery import cq

# Define the outer diameter and height of the large hollow cylinder
outer_diameter = 0.533654
height = 0.75

# Calculate the outer radius of the large hollow cylinder
outer_radius = outer_diameter / 2

# Define the wall thickness of the large hollow cylinder
wall_thickness = 0.017308

# Calculate the inner radius of the large hollow cylinder
inner_radius = outer_radius - wall_thickness

# Extrude the large hollow cylinder along the Z-axis
cylinder = (cq.Workplane('XY').circle(outer_radius).extrude(height) - cq.Workplane('XY').circle(inner_radius).extrude(height))

# Create a circle at the bottom of the cylinder to close it off
bottom_circle = cq.Workplane('XY', (0, 0, 0)).circle(outer_radius).extrude(0.001)

# Define the diameter and depth of the tiny hollow circle
tiny_diameter = 0.090144
tiny_depth = 0.034616

# Calculate the radius of the tiny hollow circle
tiny_radius = tiny_diameter / 2

# Create the tiny hollow circle in the middle of the bottom circle
tiny_hole = cq.Workplane('XY', (0, 0, 0)).circle(tiny_radius).extrude(-tiny_depth)

# Combine all the parts
cylinder_with_bottom = cylinder.union(bottom_circle)
cylinder_with_bottom_and_tiny_hole = cylinder_with_bottom.cut(tiny_hole)

# Export the result
cylinder_with_bottom_and_tiny_hole.val().exportStl("Const.stl")