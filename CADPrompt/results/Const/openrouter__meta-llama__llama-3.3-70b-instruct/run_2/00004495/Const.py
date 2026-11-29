from cadquery import cq

# Define the outer cylinder dimensions
outer_diameter = 0.85714
height = 0.75

# Define the inner cylinder dimensions for the hole
inner_diameter = 0.535714

# Create the outer cylinder
outer_cylinder = cq.Workplane("XY").circle(outer_diameter/2).extrude(height)

# Create the inner cylinder for the hole
inner_cylinder = cq.Workplane("XY").circle(inner_diameter/2).extrude(height)

# Align the inner cylinder with the outer cylinder
# This step is not necessary in CadQuery as it automatically aligns the shapes

# Subtract the inner cylinder from the outer cylinder to create the hollow cylinder
hollow_cylinder = outer_cylinder.cut(inner_cylinder)

# Export the hollow cylinder as an STL file
hollow_cylinder.val().exportStl("Const.stl")