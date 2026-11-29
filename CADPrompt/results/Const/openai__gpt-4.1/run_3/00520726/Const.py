import cadquery as cq

# Dimensions
block_length = 0.5
block_width = 0.5
block_height = 0.633333

cyl_diameter = 0.316667
cyl_radius = cyl_diameter / 2
cyl_height = 0.116667

cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
cavity_recess = 0.05  # distance from block bottom to cavity bottom

# Step 1: Create main block
block = cq.Workplane("XY").box(block_length, block_width, block_height, centered=(True, True, False))

# Step 2: Add cylinder on top, centered
cyl = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .workplane(offset=block_height)
    .circle(cyl_radius)
    .extrude(cyl_height)
)
block = block.union(cyl)

# Step 3 & 4: Create cavity, centered on bottom, offset upward by cavity_recess
# The bottom of the cavity should be cavity_recess above the block's bottom
cavity_z = cavity_recess  # because block's base is at z=0
cavity = (
    cq.Workplane("XY")
    .workplane(offset=cavity_z)
    .rect(cavity_length, cavity_width)
    .extrude(cavity_depth)
)

# Step 5: Subtract cavity from block
block = block.cut(cavity)

# Step 6: Translate so block bottom is at z=0
# Our block was already created with its base at z=0, but after union with the cylinder,
# the base remains at z=0. No further translation needed.

# Export
block.val().exportStl("Const.stl")