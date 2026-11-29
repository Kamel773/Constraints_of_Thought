import cadquery as cq

# Step 1: Create the main cylinder
outer_diameter = 1.5
height = 0.375
main_cylinder = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 2: Create the inner cutout cylinder
cutout_diameter = 0.237219
cutout_cylinder = cq.Workplane("XY").circle(cutout_diameter / 2).extrude(height)

# Step 3 & 4: Subtract the cutout from the main cylinder
result = main_cylinder.cut(cutout_cylinder)

# Export the result to STL
result.val().exportStl("Const.stl")