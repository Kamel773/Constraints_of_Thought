import cadquery as cq

# Step 1: Define main cylinder dimensions
main_diameter = 1.5
main_height = 0.375

# Step 2: Define cutout cylinder dimensions (small central hole)
cutout_diameter = 0.237219
cutout_height = main_height + 0.1  # Slightly longer to ensure through-cut

# Step 3: Create the main solid cylinder
main_cylinder = cq.Workplane("XY").circle(main_diameter / 2).extrude(main_height)

# Step 4: Create the cutout cylinder, aligned centrally
cutout = (
    cq.Workplane("XY")
    .circle(cutout_diameter / 2)
    .extrude(cutout_height)
    .translate((0, 0, -0.05))  # Center the cutout along Z to fully cut through
)

# Step 5: Subtract the cutout from the main cylinder
final_object = main_cylinder.cut(cutout)

# Export the result as STL
final_object.val().exportStl("Const.stl")