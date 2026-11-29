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
cylinder = cq.Workplane("XY").circle(outer_radius).circle(inner_radius).extrude(height)

# Create a circle at the bottom of the cylinder to close it off
bottom_circle = cq.Workplane("XY").circle(outer_radius).extrude(0.01)

# Define the diameter and depth of the tiny hollow circle
tiny_diameter = 0.090144
tiny_depth = 0.034616

# Calculate the radius of the tiny hollow circle
tiny_radius = tiny_diameter / 2

# Create the tiny hollow circle in the middle of the bottom circle
tiny_circle = cq.Workplane("XY").circle(tiny_radius).extrude(tiny_depth)

# Subtract the tiny hollow circle from the bottom circle and create a hole in the cylinder
result = (cylinder + bottom_circle).cut(tiny_circle)

# Save the result as an STL file
result.val().exportStl("Const.stl")