import cadquery as cq

# Step 1: Define main prism dimensions
length = 1.0
width = 0.1
height = 1.25

# Step 2: Extrude the prism slightly along width for solidness
extrude_amount = 0.02  # Small positive value to increase width
new_width = width + extrude_amount

# Create the main rectangular prism (centered at origin)
main_prism = (
    cq.Workplane("XY")
    .box(length, new_width, height, centered=(True, True, False))
)

# Step 3: Define hole dimensions
hole_length = 0.5
hole_width = 0.1  # matches width of original prism
hole_height = 0.075

# Step 4 & 5: Center the hole horizontally, place close to bottom with 0.25 units padding
# Prism base is at z=0 due to centered=(..., ..., False)
hole_center_x = 0
hole_center_y = 0
hole_bottom_z = 0.25
hole_center_z = hole_bottom_z + hole_height / 2

# Create the hole as a rectangular box
hole = (
    cq.Workplane("XY")
    .transformed(offset=(hole_center_x, hole_center_y, hole_center_z))
    .box(hole_length, hole_width, hole_height, centered=(True, True, True))
)

# Step 6: Subtract the hole from the prism
prism_with_hole = main_prism.cut(hole)

# Step 7: Translate for visualization
translate_vec = (0.5, 0, 0.1)  # Shift in X and Z for better view
final_solid = prism_with_hole.translate(translate_vec)

# Export as STL
final_solid.val().exportStl("Const.stl")