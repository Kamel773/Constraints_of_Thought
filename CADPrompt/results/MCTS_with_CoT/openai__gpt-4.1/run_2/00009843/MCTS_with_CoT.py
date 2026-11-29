import cadquery as cq
import math

# Dimensions for first rectangle (base)
base_length = 1.40217
base_width = 0.062517
base_height = 0.75

# Second rectangle (on top of base)
second_length = 1.27174
second_width = 0.103421
second_height = 0.75

# Trapezoid (on top of second rectangle)
trap_base = 1.33696
trap_top = 1.32  # slightly smaller than base, as per description
trap_height = 0.75
trap_apex_angle = 72  # degrees

# Start with the base rectangle
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Calculate Z top of first part
z1 = base_height / 2 + base_height / 2  # base sits at Z = 0, so just base_height

# Add the second rectangle, centered on XY, on top of the first
result = result.union(
    cq.Workplane("XY")
      .transformed(offset=(0,0,base_height))
      .box(second_length, second_width, second_height)
)

# Calculate Z top of second part
z2 = base_height + second_height

# For the trapezoid, create a profile in the YZ plane (since length is along X)
# The trapezoid's width (X) is trap_base at the bottom, trap_top at the top
# Height (Z) is trap_height
# Place the trapezoid so its bottom face is at Z = z2
# Centered on XY

# Calculate X coordinates for bottom and top
trap_base_half = trap_base / 2
trap_top_half = trap_top / 2
trap_profile = [
    (-trap_base_half, 0),         # bottom left
    (trap_base_half, 0),          # bottom right
    (trap_top_half, trap_height), # top right
    (-trap_top_half, trap_height) # top left
]

# Build the trapezoid as a wire and extrude along Y (trap_y)
# Let the Y thickness be slightly longer than second_width
trap_y = second_width + 0.02  # "slightly longer" per description
trap_y_half = trap_y / 2

# Create the trapezoid profile in the XZ plane, then extrude along Y
trap = (
    cq.Workplane("XY")
      .transformed(offset=(0,0,z2))
      .polyline(trap_profile)
      .close()
      .extrude(trap_y)
)

result = result.union(trap)

result.val().exportStl("MCTS_with_CoT.stl")