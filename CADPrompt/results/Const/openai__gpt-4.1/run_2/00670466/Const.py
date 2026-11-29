import cadquery as cq
import math

# Parameters
base_length = 0.150756
height = 1.5
extrude_height = 0.188445

# The triangle is isosceles with base on XY plane centered at origin,
# two base angles ~90 deg, so apex is nearly straight above base center.
# Let base vertices be A and B, apex C.
# Place A at (-base_length/2, 0, 0), B at (+base_length/2, 0, 0),
# The apex C is at (0, h, 0), with h=height and base at y=0.
# This creates an isosceles triangle with two equal sides nearly perpendicular to the base.

# Define triangle vertices
A = (-base_length/2, 0)
B = ( base_length/2, 0)
C = (0, height)

# Create 2D triangle sketch
result = (
    cq.Workplane("XY")
    .polyline([A, B, C, A])
    .close()
    .extrude(extrude_height)
)

# Export to STL
result.val().exportStl("Const.stl")