import cadquery as cq

# Block dimensions
length = 0.47368
width = 0.31579
height = 0.75

# Cylinder (hole) parameters
dia = 0.196206
hole_radius = dia / 2
hole_clearance = 0.01  # for full cut-through
hole_top_offset = 0.146132  # distance from top surface to top of cylinder

# Slit parameters
slit_width = 0.007895
slit_depth = 0.196132

# Create the main block
block = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Midpoint of the block (in XY)
mid_x = 0
mid_y = 0

# Cylinder's Z position: top of cylinder is (height - hole_top_offset), so center is:
hole_cyl_center_z = height - hole_top_offset - (height + hole_top_offset) / 2 + hole_radius
hole_cyl_center_z = height - hole_top_offset - hole_radius  # center of cylinder

# Cut the cylindrical hole (full depth)
hole_center_z = height - hole_top_offset - hole_radius
hole_cut = (
    block
    .workplane(offset=height - hole_top_offset)
    .center(mid_x, mid_y)
    .hole(dia, height + hole_clearance)
)

# Slit: from top surface, starting at edge of hole, to nearest short edge (width direction)
# We'll extend the slit along the +Y direction (width is along Y axis)
# Start at the top surface
top_z = height
slit_length = (width / 2) - hole_radius  # from hole edge to block edge (short edge)
slit_start_y = 0 + hole_radius  # tangent to hole in +Y
slit_x = 0  # centered in X
slit_y = slit_start_y + slit_length / 2  # center of slit

slit = (
    cq.Workplane("XY")
    .center(slit_x, slit_start_y + slit_length / 2)
    .rect(slit_width, slit_length)
    .extrude(-slit_depth)
)

# Position slit at the top surface
slit = slit.translate((0, 0, height))

# Cut the slit from the block with hole
result = hole_cut.cut(slit)

result.val().exportStl("MCTS_with_Const.stl")
