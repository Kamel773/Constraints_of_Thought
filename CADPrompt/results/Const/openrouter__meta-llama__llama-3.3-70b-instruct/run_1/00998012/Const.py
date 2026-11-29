from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
base_plate = cq.Workplane("XY").rect(0.9375, 1.5)

# Step 2: Extrude the rectangular base plate to form the base block.
base_block = base_plate.extrude(0.375)

# Step 3: Design an L-shaped sketch with specified arm dimensions.
L_sketch = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(0.234375, 0)
    .lineTo(0.234375, 0.328125)
    .lineTo(0.9375 + 0.234375, 0.328125)
    .close()
)

# Step 4: Position the L-shaped sketch on top of the rectangle, aligning it with one corner.
L_sketch_aligned = L_sketch.translate((0, 0, 0.375))

# Step 5: Extrude the L-shaped sketch upwards to create an L-shaped block.
L_block = L_sketch_aligned.extrude(0.328125)

# Step 6: Center the entire structure vertically by translating it.
final_structure = base_block.union(L_block).translate((0, 0, -0.1875))

# Export the final structure as an STL file
final_structure.val().exportStl("Const.stl")