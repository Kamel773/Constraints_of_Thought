import cadquery as cq

# Block dimensions
length = 0.47368
width = 0.31579
height = 0.75

# Cylinder (hole) parameters
diameter = 0.196206
radius = diameter / 2.0
cyl_offset_from_top = 0.146132
cyl_depth = height - cyl_offset_from_top  # negative extrusion depth

# Slit parameters
slit_width = 0.007895
slit_depth = 0.196132
slit_length = width / 2.0 + radius  # from hole center to edge (shorter width)

# Start with the block
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Create the circular hole (cylinder), positioned as described
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .transformed(offset=(0, 0, -cyl_offset_from_top))
    .hole(diameter, cyl_depth)
)

# Create the slit: from top of hole to short edge, full height down to depth
# The slit starts at the hole center and extends in +Y (to the width edge)
slit_start_y = 0  # at hole center along Y
slit_end_y = (width / 2.0)
slit_length = slit_end_y - radius  # distance from hole edge to edge

# Since the slit must extend from the top of the hole (at Z = height - cyl_offset_from_top),
# down to height - cyl_offset_from_top - slit_depth
slit_top_z = height - cyl_offset_from_top
slit_bottom_z = slit_top_z - slit_depth

# Build the slit as a thin box and cut it
slit = (
    cq.Workplane("XY")
    .center(0, radius + (slit_width / 2.0))
    .rect(slit_width, (width / 2.0) - radius)
    .extrude(-slit_depth, combine=False)
    .translate((0, 0, slit_top_z))
)

# Cut the slit
result = result.cut(slit)

# Export to STL
result.val().exportStl("ToT.stl")