import cadquery as cq

# Dimensions
block_length = 0.5
block_width = 0.5
block_height = 0.633333

cyl_height = 0.116667
cyl_diameter = 0.316667

cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
cavity_recess = 0.05  # Distance from bottom face to bottom of cavity

# Step 1: Create the main rectangular block
block = cq.Workplane("XY").box(block_length, block_width, block_height, centered=(True, True, False))

# Step 2: Add a cylinder on top of the block, centered
cyl = (
    cq.Workplane("XY")
    .workplane(offset=block_height)
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)
model = block.union(cyl)

# Step 3 & 4: Create cavity (recessed from bottom by 0.05 units)
cavity_z = cavity_depth + cavity_recess  # How far up to start cavity so bottom is 0.05 above block bottom
cavity = (
    cq.Workplane("XY")
    .workplane(offset=cavity_recess)
    .rect(cavity_length, cavity_width)
    .extrude(cavity_depth)
)
model = model.cut(cavity)

# Step 5: Translate so bottom face is at z=0 (already ensured by 'centered=False' in block)
# (No further translation needed)

# Export
model.val().exportStl("Const.stl")