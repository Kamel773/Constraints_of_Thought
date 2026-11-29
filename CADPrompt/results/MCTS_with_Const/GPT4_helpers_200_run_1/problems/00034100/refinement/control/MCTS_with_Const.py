import cadquery as cq

# Block dimensions
length = 0.47368
width = 0.31579
height = 0.75

# Cylinder (hole) parameters
dia = 0.196206
hole_radius = dia / 2
hole_top_offset = 0.146132  # distance from top surface to top of block

# Slit parameters
slit_width = 0.007895
slit_depth = 0.196132

# Create the main block (anchored at Z=0 on bottom)
block = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Cylinder hole: center at midpoint XY, center Z = height - hole_top_offset - hole_radius
hole_center_z = height - hole_top_offset - hole_radius
hole = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=hole_center_z)
    .circle(hole_radius)
    .extrude(-height*2)
)

block_with_hole = block.cut(hole)

# Slit: from tangent of hole in +Y to outer +Y edge, at top surface, depth downwards
# The hole is centered at (0, 0), so tangent point is y = hole_radius
# The block edge in +Y is at y = width/2, so slit length is:
slit_length = (width/2) - hole_radius
# The center of the slit rectangle is at y = hole_radius + slit_length / 2
slit_center_y = hole_radius + slit_length/2
slit_center_x = 0
slit_center_z = height - (slit_depth/2)

slit = (
    cq.Workplane("XY")
    .center(slit_center_x, slit_center_y)
    .rect(slit_width, slit_length)
    .extrude(-slit_depth)
)
# Since extrusion is negative, and the workplane is at Z=0, move slit up so top face is flush with block top
slit = slit.translate((0, 0, height))

# Subtract slit from block with hole
result = block_with_hole.cut(slit)

result.val().exportStl("MCTS_with_Const.stl")
