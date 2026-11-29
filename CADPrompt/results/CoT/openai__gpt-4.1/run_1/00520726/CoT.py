import cadquery as cq

# Step 1: Create the main rectangular block
g_block = cq.Workplane("XY").box(0.5, 0.5, 0.633333)

# Step 2: Add the cylinder on top (centered)
cyl_height = 0.116667
cyl_diam = 0.316667
block_top_z = 0.633333 / 2
cylinder = (
    cq.Workplane("XY")
    .workplane(offset=block_top_z)
    .circle(cyl_diam / 2)
    .extrude(cyl_height)
)

# Step 3: Combine block and cylinder
combined = g_block.union(cylinder)

# Step 4: Create the bottom cavity (centered in X and Y, bottom recessed 0.05 from block bottom)
cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
block_bottom_z = -0.633333 / 2
cavity_bottom_z = block_bottom_z + 0.05  # start of cavity
cavity_center_z = cavity_bottom_z + cavity_depth / 2

cavity = (
    cq.Workplane("XY")
    .workplane(offset=cavity_center_z)
    .box(cavity_length, cavity_width, cavity_depth)
)

# Step 5: Subtract the cavity from the combined solid
final = combined.cut(cavity)

# Step 6: Translate the entire model so that the base of the rectangle aligns with Z=0
# The block's base is at -0.633333 / 2, so move up by 0.633333 / 2
final = final.translate((0, 0, 0.633333 / 2))

# Export to STL
final.val().exportStl("CoT.stl")
