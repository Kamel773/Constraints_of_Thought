import cadquery as cq
import math

# Dimensions for first rectangle (base)
length1 = 1.40217
width1 = 0.062517
height1 = 0.75

# Dimensions for second rectangle (slightly smaller width, on top of first)
length2 = 1.27174
width2 = 0.103421  # slightly wider than the first in width, but description says 'widths on left and right sides are slightly smaller' => so width2 > width1
height2 = 0.75

# Trapezoid (isosceles, vertical, on top of second rectangle)
base_trap = 1.33696   # base width (bottom of trapezoid)
top_trap = 1.25       # slightly smaller than base
trap_height = 0.75
trap_angle_deg = 72

# Start with the first rectangle (base)
base = (
    cq.Workplane("XY")
    .rect(length1, width1)
    .extrude(height1)
)

# Place the second rectangle on top of the first, centered
second_rect = (
    cq.Workplane("XY")
    .workplane(offset=height1)
    .rect(length2, width2)
    .extrude(height2)
)

# Place the trapezoid on top of the second rectangle, centered
# The trapezoid's base width is slightly longer than the second rectangle's length
trap_profile = (
    cq.Workplane("XY")
    .workplane(offset=height1 + height2)
    .polyline([
        (-base_trap/2, -trap_height/2),
        (base_trap/2, -trap_height/2),
        (top_trap/2, trap_height/2),
        (-top_trap/2, trap_height/2),
        (-base_trap/2, -trap_height/2)
    ])
    .close()
    .extrude(trap_height)
)

# Combine all parts
result = base.union(second_rect).union(trap_profile)

# Export as STL
result.val().exportStl("CoT.stl")