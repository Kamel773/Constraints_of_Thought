import cadquery as cq

# Block dimensions
length = 0.47368
width = 0.31579
height = 0.75

# Hole (cylinder) parameters
dia_hole = 0.196206
r_hole = dia_hole / 2
hole_offset_below_top = 0.146132

# Slit parameters
slit_width = 0.007895
slit_depth = 0.196132

# Create the main block
block = cq.Workplane('XY').box(length, width, height)

# The center of the top face is at Z = height/2
# The cylinder's top is below the top surface
cyl_top_z = height/2 - hole_offset_below_top
cyl_height = height  # Make sure it cuts through entire block
cyl_base_z = cyl_top_z - cyl_height

# Cut the hole
hole_cyl = (
    cq.Workplane('XY')
    .center(0, 0)
    .workplane(offset=cyl_top_z)
    .circle(r_hole)
    .extrude(-cyl_height)
)
block = block.cut(hole_cyl)

# Now, create the slit
# The slit starts at the top surface, at the edge of the hole, and extends to the nearest short edge (width direction)
# Find the direction: the shorter edge is width (Y direction)
# The slit will run from hole center (0,0) + r_hole in Y (top of circular hole), to width/2 (top short edge)
# Let's make the slit a thin rectangle in the Y direction, centered in X.

# Calculate slit path: from (0, r_hole) to (0, width/2)
slit_length = (width / 2) - r_hole

# Rectangle center: halfway between (0, r_hole) and (0, width/2): y_center = (r_hole + width/2)/2
slit_y_start = r_hole
slit_y_end = width / 2
slit_y_center = (slit_y_start + slit_y_end)/2
slit_x_center = 0

# Rectangle size: length in Y = slit_length, width in X = slit_width; thickness in Z = slit_depth
# It is extruded downward from the top surface

slit = (
    cq.Workplane('XY')
    .workplane(offset=height/2)
    .center(slit_x_center, slit_y_center)
    .rect(slit_width, slit_y_end - slit_y_start)
    .extrude(-slit_depth)
)

result = block.cut(slit)

result.val().exportStl("MCTS_with_CoT.stl")