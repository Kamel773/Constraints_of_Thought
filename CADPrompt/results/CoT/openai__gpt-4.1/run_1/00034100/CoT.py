import cadquery as cq

# Block dimensions
length = 0.47368
width = 0.31579
height = 0.75

# Cylinder (hole) specs
dia = 0.196206
radius = dia / 2
# Top of cylinder is 0.146132 below top surface
cyl_top_offset = 0.146132
# Therefore, start hole at (height - cyl_top_offset), and go downward (negative extrude)
hole_depth = height - cyl_top_offset

# Slit specs
slit_width = 0.007895
slit_depth = 0.196132
slit_length = (width / 2) + (dia / 2)  # from center of block to short edge (width)

# 1. Create main block
block = cq.Workplane('XY').box(length, width, height)

# 2. Cut circular hole (cylinder)
hole_center_z = (height / 2) - cyl_top_offset
block = (
    block.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(0, 0)
    .transformed(offset=(0, 0, -cyl_top_offset))
    .hole(dia, height - cyl_top_offset)
)

# 3. Cut wire-cutter slit
# The slit should be aligned with the center of the hole and extend from the top of the hole to the short edge (width direction).
# We'll create a thin rectangle, extrude it down from the top to the slit depth, and cut it away.
slit_start_y = (dia / 2)  # starts at the edge of the hole
slit_end_y = (width / 2)  # goes to the outer edge
slit_length = slit_end_y - slit_start_y + 0.001  # small tolerance to ensure it cuts through

slit = (
    cq.Workplane('XY')
    .center(0, slit_start_y + slit_length / 2)
    .rect(slit_width, slit_length)
    .extrude(-slit_depth)
)

block = block.cut(slit)

# Export to STL
block.val().exportStl("CoT.stl")