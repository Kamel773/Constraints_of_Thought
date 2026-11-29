from cadquery import cq

# Define the dimensions
outer_diameter = 0.533654
height = 0.75
wall_thickness = 0.01738
tiny_circle_diameter = 0.090144
tiny_circle_depth = 0.034616

# Create the large hollow cylinder
result = (cq.Workplane("XY").circle(outer_diameter / 2).extrude(height))

# Create a circle at the bottom of the cylinder to close it off
cylinder_bottom_circle = (cq.Workplane("XY").circle(outer_diameter / 2).extrude(0.001))  # extrude by a small amount to create a solid
result = result.union(cylinder_bottom_circle)

# Create a tiny hollow circle in the middle of the bottom circle
tiny_hollow_circle = (cq.Workplane("XY").circle(tiny_circle_diameter / 2).extrude(-tiny_circle_depth))
result = result.union(tiny_hollow_circle)

# Add fillet to the large hollow cylinder
result = result.faces("<Z").fillet(wall_thickness)

# Save the result as an STL file
result.val().exportStl("Const.stl")