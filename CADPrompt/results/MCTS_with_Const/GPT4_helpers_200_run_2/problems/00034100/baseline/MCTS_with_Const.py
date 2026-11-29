import cadquery as cq

# Block dimensions
length = 0.47368
width = 0.31579
height = 0.75

# Cylinder (hole) specs
diam = 0.196206
radius = diam / 2.0
top_offset = 0.146132  # distance from top face to top of cylinder/hole

# Slit specs
slit_width = 0.007895
slit_depth = 0.196132  # from top surface down

# Create the rectangular block
block = cq.Workplane("XY").box(length, width, height)

# Calculate the Z position for the start of the cylinder
# The block is centered at Z=0; top face is at +height/2
cyl_top_z = (height / 2) - top_offset
# The cylinder needs to cut down through the block, so extrude downward (negative direction)
cyl_travel = height - top_offset + 0.01  # extra to ensure through cut

# Cut the cylindrical hole
block = (
    block
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(0, 0, -top_offset))
    .hole(diam, depth=cyl_travel)
)

# Slit: from the top of the hole to the nearest short edge (width direction)
# Block is centered at (0,0), width along Y, length along X
# The hole center is at (0,0), so the closest short edge is at Y = +(width/2)
# The slit will be a thin rectangle, width = slit_width, length = from hole center to edge
slit_length = (width / 2) - radius + 0.001  # +0.001 to ensure it connects fully
slit_center_y = radius + slit_length / 2
# The slit rectangle will be extruded down from the block's top face

slit = (
    cq.Workplane("XY")
    .center(0, slit_center_y)
    .rect(slit_width, slit_length)
    .extrude(-slit_depth)
)

# Subtract the slit from the block
result = block.cut(slit)

result.val().exportStl("MCTS_with_Const.stl")