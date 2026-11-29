import cadquery as cq

# Block dimensions
length = 0.47368
width = 0.31579
height = 0.75

# Hole (cylinder) parameters
diameter = 0.196206
radius = diameter / 2
top_offset = 0.146132  # Distance from block's top to cylinder's top

# Slit parameters
slit_width = 0.007895
slit_depth = 0.196132  # Depth from top surface downward

# 1. Create the rectangular block
result = cq.Workplane("XY").box(length, width, height)

# 2. Cut the circular through-hole
# The cylinder's top is 0.146132 below the block's top, so its center is:
# block_top_z - top_offset - (height/2) (since box is centered at Z=0)
hole_center_z = (height / 2) - top_offset - (height / 2)  # = -top_offset
hole_center = (0, 0, -top_offset)

result = result.faces(">Z").workplane(centerOption="CenterOfMass") \
    .center(0, 0) \
    .transformed(offset=(0, 0, -top_offset)) \
    .hole(diameter, height)

# 3. Cut the thin slit
# The slit starts at the top of the block, aligned with the hole center, extends toward the nearest short (width) edge
# We'll align the slit along the Y axis, since width < length
# The slit needs to connect from the hole to the nearest short edge, so we'll make it long enough to cross the block
# The slit is a thin rectangle extruded down from the top surface
slit_length = (width / 2) + radius + 0.01  # Ensures it starts at hole edge and reaches block edge
# The slit rectangle center is at (0, slit_y, 0), where slit_y is from hole center (0,0)
slit_y = (width / 2) - (slit_length / 2)

slit_profile = (
    cq.Workplane("XY")
    .center(0, slit_y)
    .rect(slit_width, slit_length)
)

# Extrude the slit profile downward from the top face
slit_solid = slit_profile.workplane(offset=height / 2).extrude(-slit_depth)

# Subtract slit from block
result = result.cut(slit_solid)

result.val().exportStl("MCTS_with_CoT.stl")