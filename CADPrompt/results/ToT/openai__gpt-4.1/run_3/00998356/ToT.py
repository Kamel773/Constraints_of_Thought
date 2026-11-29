import cadquery as cq
import math

# Parameters
base_length = 1.19143
height = 0.85714
fillet_radius = 0.094286
outer_fillet_diameter = 0.214604
outer_fillet_radius = outer_fillet_diameter / 2
hole_diameter = 0.094286
top_flat_height = 0.85714  # From base
thickness = 0.085714

# Helper: Calculate triangle vertices
half_base = base_length / 2
p1 = (-half_base, 0)
p2 = (half_base, 0)
p3 = (0, height)

# Create initial triangle sketch
tri_sketch = (
    cq.Sketch()
    .segment(p1, p2)
    .segment(p2, p3)
    .segment(p3, p1)
    .close()
)

# Apply fillet (rounded corners) at bottom corners
tri_sketch = tri_sketch.fillet(
    fillet_radius, [p1, p2]
)

# Cut the top corner with a straight line to flatten the top
flat_offset = 0.07  # How much to cut off; adjust as needed for a small flat
flat_y = top_flat_height - flat_offset
flat_width = 0.25  # Width of the flat edge (adjust as needed)
flat_x1 = -flat_width / 2
flat_x2 = flat_width / 2
flat_p1 = (flat_x1, flat_y)
flat_p2 = (flat_x2, flat_y)
tri_sketch = tri_sketch.segment(flat_p1, flat_p2).close()

# Place holes near each corner (offset slightly inward for manufacturability)
hole_offset = 0.13  # Distance from each vertex (adjust as needed)
hole_positions = [
    (p1[0] + hole_offset, p1[1] + hole_offset),
    (p2[0] - hole_offset, p2[1] + hole_offset),
    (0, height - hole_offset)
]
for pos in hole_positions:
    tri_sketch = tri_sketch.circle(hole_diameter / 2, center=pos, mode='s')

# Build 3D part
tri_solid = (
    cq.Workplane("XY")
    .placeSketch(tri_sketch)
    .extrude(thickness)
)

# Outer fillet at bottom corners (more generous rounding)
tri_solid = tri_solid.edges('|Z').fillet(outer_fillet_radius)

# Cut rectangular notch from top flat edge
notch_width = 0.18
notch_height = 0.13
notch_depth = thickness + 0.01
notch_x = 0
notch_y = flat_y + 0.01  # Slightly above flat
tri_solid = tri_solid.cut(
    cq.Workplane("XY")
    .center(notch_x, notch_y)
    .rect(notch_width, notch_height)
    .extrude(notch_depth)
)

# Cut cylindrical hole near base center
base_hole_radius = 0.09
base_hole_y = 0.10  # Slightly above the base
tri_solid = tri_solid.cut(
    cq.Workplane("XY")
    .center(0, base_hole_y)
    .circle(base_hole_radius)
    .extrude(thickness + 0.01)
)

# Final orientation and positioning
final = tri_solid.rotate((0,0,0), (1,0,0), 180)  # Flip if desired
final = final.translate((0,0,0))  # Adjust as needed

# Export to STL
final.val().exportStl("ToT.stl")