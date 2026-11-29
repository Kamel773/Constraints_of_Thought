import cadquery as cq

# Dimensions
length = 0.47368
width = 0.31579
height = 0.75
hole_diameter = 0.196206
hole_radius = hole_diameter / 2
hole_offset_from_top = 0.146132
slit_width = 0.007895
slit_depth = 0.196132  # Depth from top surface

# Create the rectangular block
block = cq.Workplane("XY").box(length, width, height)

# Calculate the position for the hole
hole_center_z = height/2 - hole_offset_from_top  # relative to box center

# Cut the circular hole
block = (
    block
    .faces(">Z")  # top face
    .workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)
    .transformed(offset=(0, 0, -hole_offset_from_top))
    .hole(hole_diameter, height)  # negative extrusion through full height
)

# Create the slit as a thin rectangle
# The slit starts at the top surface, aligned with the center of the hole,
# and extends from the edge of the hole to the nearest short edge.

# Slit starts at (0, y0), where y0 is the hole's center.
# The slit goes from the edge of the hole to the nearest short edge (width-direction).
# We'll place the slit so that one of its edges is tangent to the hole (at y=0),
# and it extends in the +Y direction to the short (+Y) edge.

# The slit length is from the center of the hole to the edge of the block along +Y
slit_length = (width / 2) - hole_radius

# The slit is a thin rectangle, starting at the edge of the hole (centered at x=0),
# extending in +Y direction. Its depth is slit_depth.

slit = (
    cq.Workplane("XY")
    .center(0, hole_radius)
    .rect(slit_width, slit_length)
    .extrude(-slit_depth)  # extrude down from top surface
)

# Cut the slit from the block
final = block.cut(slit)

# Export the result
final.val().exportStl("CoT_RS.stl")
