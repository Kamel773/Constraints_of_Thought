from cadquery import cq

# Define the outer cylinder dimensions
outer_diameter = 0.75
height = 1.5

# Define the inner hole dimensions
inner_diameter = 0.3125

# Create the outer cylinder
outer_cylinder = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Create the inner hole
inner_hole = cq.Workplane("XY").circle(inner_diameter / 2).extrude(height)

# Subtract the inner hole from the outer cylinder
hollow_cylinder = outer_cylinder.cut(inner_hole)

# Export the hollow cylinder as an STL file
hollow_cylinder.val().exportStl("Const.stl")