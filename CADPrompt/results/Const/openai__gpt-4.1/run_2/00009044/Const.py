import cadquery as cq

# Step 1: Create the main cylinder
cylinder_height = 0.375
cylinder_diameter = 1.5
main_cylinder = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# Step 2: Create the central cutout cylinder (through-hole)
cutout_diameter = 0.237219
cutout_cylinder = (
    cq.Workplane("XY")
    .circle(cutout_diameter / 2)
    .extrude(cylinder_height)
)

# Step 3: Subtract the cutout from the main cylinder
final_object = main_cylinder.cut(cutout_cylinder)

# Export the result as STL
final_object.val().exportStl("Const.stl")