from cadquery import cq

cq = cq

# Define the outer cylinder dimensions
outer_diameter = 0.07812
height = 0.75

# Define the inner cylinder dimensions
inner_diameter = 0.046741

# Create the outer cylinder
outer_cylinder = cq.Workplane("XY").circle(outer_diameter/2).extrude(height)

# Create the inner cylinder
inner_cylinder = cq.Workplane("XY").circle(inner_diameter/2).extrude(height)

# Subtract the inner cylinder from the outer cylinder to create a hollow cylinder
hollow_cylinder = outer_cylinder - inner_cylinder

# Center the hollow cylinder vertically by translating it along the Z-axis
translated_cylinder = hollow_cylinder.translate((0, 0, height/2))

# Export the translated cylinder as an STL file
translated_cylinder.val().exportStl("Const.stl")