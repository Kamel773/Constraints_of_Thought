import cadquery as cq

# Block dimensions
length = 0.47368
width = 0.31579
height = 0.75

# Cylinder (hole) dimensions
cyl_diameter = 0.196206
cyl_radius = cyl_diameter / 2
cyl_top_offset_from_top = 0.146132  # distance from top surface to cylinder top
cyl_extrude_depth = height - cyl_top_offset_from_top  # extrude through to bottom

# Slit dimensions
slit_width = 0.007895
slit_depth = 0.196132  # depth from top surface
slit_length = (width / 2) + (cyl_radius)  # extend from hole edge to short edge

# 1. Create the block
result = cq.Workplane("XY").box(length, width, height)

# 2. Cut the cylinder hole
hole_z = (height / 2) - cyl_top_offset_from_top  # z-height of top of cylinder relative to box center
result = (
    result.faces("+Z")
    .workplane(offset=-cyl_top_offset_from_top)
    .center(0, 0)
    .hole(cyl_diameter, height)
)

# 3. Cut the slit from the top of the hole to the short edge
# We'll cut the slit as a thin rectangle
# The slit starts at the top surface, center at the midpoint of the block, at the hole's x=0, y=0
# It extends from just beyond the hole edge to the short edge (along the width, so y-direction)
slit_start_y = cyl_radius  # just past the center hole
slit_end_y = (width / 2)  # to the +Y short edge
slit_length = slit_end_y - slit_start_y + 0.001  # a little extra to ensure it cuts through

# The slit will be a thin box extruded downward
slit = (
    cq.Workplane("XY")
    .center(0, slit_start_y + slit_length / 2)
    .rect(slit_width, slit_length)
    .extrude(-slit_depth)
)

# Cut the slit from the block
result = result.cut(slit)

# Export STL
result.val().exportStl("CoT.stl")