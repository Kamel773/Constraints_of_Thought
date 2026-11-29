from cadquery import cq

# Step 1: Create a cylindrical object with specified dimensions
height = 0.09494
outer_diameter = 1.5
cylinder = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 2: Define the central hole's dimensions
hole_diameter = 0.93038
hole_height = 0.09494
hole = cq.Workplane("XY").circle(hole_diameter / 2).extrude(hole_height)

# Step 3: Position the hole at the center of the cylinder
# This is implicitly handled by CadQuery as we are creating both shapes at the origin

# Step 4: Create the central hole through the cylinder
result = cylinder.cut(hole)

# Export the result as an STL file
result.val().exportStl("Const.stl")