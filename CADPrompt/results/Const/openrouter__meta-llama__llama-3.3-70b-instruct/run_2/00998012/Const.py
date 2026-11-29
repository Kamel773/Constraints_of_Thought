from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
base_plate = cq.Workplane("XY").rect(0.9375, 1.5)

# Step 2: Extrude the rectangle to form the base block.
base_block = base_plate.extrude(0.375)

# Step 3: Design an L-shaped sketch with specified arm dimensions.
L_shape = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(0.234375, 0)
    .lineTo(0.234375, 0.328125)
    .lineTo(0.9375 + 0.234375, 0.328125)
    .close()  # Close the L-shape
)

# Step 4: Position the L-shaped sketch on top of the rectangle, aligning with one corner.
L_shape_aligned = L_shape.center((0.9375 / 2) + 0.234375 / 2, 1.5 / 2).translate((0, 0, 0.375))

# Step 5: Extrude the L-shaped sketch upwards to create an L-shaped block.
L_block = L_shape_aligned.extrude(0.328125)

# Step 6: Combine the base block and the L-shaped block.
structure = base_block.union(L_block)

# Center the structure vertically by translating it half the height of the base block.
final_structure = structure.translate((0, 0, -0.375 / 2))

# Save the final structure as an STL file.
final_structure.val().exportStl("Const.stl")