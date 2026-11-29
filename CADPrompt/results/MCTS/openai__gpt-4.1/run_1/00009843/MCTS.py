import cadquery as cq
import math

# Base rectangle dimensions
base_length = 1.40217
base_width = 0.062517
base_height = 0.75

# Second rectangle (smaller, centered on top of base)
second_length = 1.27174
second_width = 0.103421
second_height = 0.75

# Trapezoid dimensions
trap_base = 1.33696  # bottom width of trapezoid (on top of 2nd rectangle)
trap_top = 1.3       # slightly smaller than base (choose a plausible value)
trap_height = 0.75
trap_angle_deg = 72

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Calculate placement for second rectangle (centered)
second_offset_x = (base_length - second_length) / 2
second_offset_y = (base_width - second_width) / 2

# Add the second rectangle on top, centered
# Use workplane(origin=(0, y_offset, z_offset)) instead of .faces('+Z').workplane('CenterOfMass')
result = (
    result
    .workplane(offset=base_height)
    .rect(second_length, second_width)
    .extrude(second_height)
)

# Calculate placement for trapezoid
trap_half_base = trap_base / 2
trap_half_top = trap_top / 2

trap_pts = [
    (-trap_half_base, -trap_height/2),   # bottom left
    ( trap_half_base, -trap_height/2),   # bottom right
    ( trap_half_top,  trap_height/2),    # top right
    (-trap_half_top,  trap_height/2),    # top left
]

# Place the trapezoid on top of the second rectangle
# Use the correct offset for the top face
result = (
    result
    .workplane(offset=base_height + second_height)
    .polyline(trap_pts)
    .close()
    .extrude(trap_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")