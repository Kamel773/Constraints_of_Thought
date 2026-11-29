import cadquery as cq
import math

# Dimensions
rect_length = 0.5        # X direction
rect_width = 0.433013    # Y direction
extrude_height = 0.125   # Desk top thickness
hex_diameter = 0.5       # Across-flats of hexagon legs
hex_radius = hex_diameter / 2
leg_extrude = 0.75

# Calculate triangle cut size for octagon corners
def get_oct_corner_cut(length, width):
    # For a rectangle, size of triangle cut from each corner to form a regular octagon
    c1 = length / (1 + math.sqrt(2))
    c2 = width / (1 + math.sqrt(2))
    return min(c1, c2)

corner_cut = get_oct_corner_cut(rect_length, rect_width)

# 1. Sketch rectangle on XY and cut triangles from corners to get octagon
# The bug in the original code:
# .vertices().rect(...).cutThruAll() fails because .vertices() creates a selector for the rectangle's vertices,
# and .rect(...) on that context creates 4 small rectangles at the corners, NOT triangles. Then .cutThruAll() is invalid
# as there's no solid yet -- only wires.
# Instead, it's best to directly create the octagon's polygon outline and extrude it.

# The octagon needs to fit inside the rectangle.
# Calculate diameter across the flats for the octagon that fits inside the rectangle.
octagon_flat = min(rect_length, rect_width)
octagon_radius = octagon_flat/2 / math.cos(math.pi/8)

result = (
    cq.Workplane("XY")
    .polygon(8, 2*octagon_radius)
    .extrude(extrude_height)
)

# 3. Place two large regular hexagons on each end, aligned with the short sides (Y direction)
hex_y_offset = 0.5 * rect_width
hex_centers = [
    (0,  hex_y_offset, extrude_height),
    (0, -hex_y_offset, extrude_height)
]

for center in hex_centers:
    wp = cq.Workplane("XY").moveTo(center[0], center[1])
    hex_prism = wp.polygon(6, hex_diameter).extrude(leg_extrude)
    result = result.union(hex_prism)

# Save to STL
result.val().exportStl("MCTS.stl")