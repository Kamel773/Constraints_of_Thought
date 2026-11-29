import cadquery as cq

# Dimensions
total_length = 0.47368
width = 0.31579
height = 0.75
hole_diameter = 0.196206
hole_radius = hole_diameter / 2
hole_top_offset = 0.146132  # distance from rectangle's top surface to top of hole
slit_width = 0.007895
slit_depth = 0.196132  # from top surface down

# Create base block
block = cq.Workplane("XY").box(total_length, width, height)

# Position for hole: centered in XY, offset from top in Z
hole_center_z = (height / 2) - hole_top_offset - (height - hole_top_offset) / 2
hole_cylinder_length = height  # ensure it cuts through

hole = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=(height / 2) - hole_top_offset)
    .circle(hole_radius)
    .extrude(-height)
)

# Subtract hole from block
result = block.cut(hole)

# Slit: from top of circular hole to nearest short edge (width direction)
# The slit is centered on the circle's X position (center), and runs from the top surface down to slit_depth
# The slit starts at the circle's perimeter on the width axis and extends to the edge

# Slit parameters
slit_length = (width / 2) - hole_radius  # from hole edge to block edge
slit_height = slit_depth
slit_x = 0  # centered in X
slit_y = (hole_radius + (width / 2)) / 2  # halfway between hole edge and width edge
slit_z_top = height / 2  # top surface

# Build slit as a thin rectangular prism
slit_box = (
    cq.Workplane("XY")
    .center(0, (width / 2) - (slit_width / 2))
    .workplane(offset=height / 2 - slit_depth / 2)
    .rect(slit_width, (width / 2) - hole_radius)
    .extrude(-slit_depth)
)

# To connect slit to the hole, we want the slit to start at the tangent point of the hole and run to the edge
# Instead of a box, let's make a thin rectangle that starts flush with the hole and ends at the block edge
# We'll use a slot-shaped cut

from math import sqrt

# Start at (0, hole_radius) and end at (0, width/2) in Y (X centered)
slit_length = (width / 2) - hole_radius
slit_center_y = hole_radius + slit_length / 2

slit = (
    cq.Workplane("XY")
    .center(0, slit_center_y)
    .workplane(offset=height / 2)
    .rect(slit_width, slit_length)
    .extrude(-slit_depth)
)

# Subtract slit from result
result = result.cut(slit)

# Export
result.val().exportStl("CoT.stl")