import cadquery as cq

# Step 1: Define parameters
cylinder_height = 0.09494
cylinder_diameter = 1.5
hole_diameter = 0.93038

# Step 2: Create main solid cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# Step 3: Create central hole as a cylinder
hole = (
    cq.Workplane("XY")
    .circle(hole_diameter / 2)
    .extrude(cylinder_height)
)

# Step 4: Subtract the hole from the main cylinder
final_object = cylinder.cut(hole)

# Export the result as STL
final_object.val().exportStl("Const.stl")