import cadquery as cq

# Parameters
block_length = 0.5
block_width = 0.5
block_height = 0.633333

cyl_diameter = 0.316667
cyl_height = 0.116667

cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
cavity_bottom_offset = 0.05  # Distance from block bottom to cavity floor

# Step 1: Create the main rectangular block
block = cq.Workplane("XY").box(block_length, block_width, block_height, centered=(True, True, False))

# Step 2: Add cylinder on top, centered
cyl_base_z = block_height  # Top of the block
cylinder = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=block_height)
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

assembly = block.union(cylinder)

# Step 3 & 4: Create the cavity on the bottom, centered, with bottom offset
# The cavity's bottom should be cavity_bottom_offset above the block bottom
# So its top face is at z = cavity_bottom_offset + cavity_depth
cavity_pos_z = cavity_bottom_offset  # Lower face of the cavity
cavity = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=cavity_pos_z)
    .box(cavity_length, cavity_width, cavity_depth, centered=(True, True, False))
)

# Subtract the cavity from the assembly
final = assembly.cut(cavity)

# Step 5: Align block base to z=0 (already at z=0, but ensure)
# Since our block starts at z=0, no further translation is needed

# Export
final.val().exportStl("Const.stl")