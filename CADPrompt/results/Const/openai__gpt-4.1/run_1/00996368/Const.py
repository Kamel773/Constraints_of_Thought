import cadquery as cq

# Step 1: Define main rectangle dimensions
rect_width = 0.399631
rect_height = 0.091591

# Step 3: Define semi-hexagon parameters
semi_hex_length = (2/3) * rect_width  # Length along rectangle's long edge
semi_hex_max_width = 0.188808         # Maximum width from the edge (perpendicular)
extrude_height = 0.133054

# Start a 2D workplane
sketch = cq.Workplane("XY")

# Draw the base rectangle (lower left at (0,0))
sketch = sketch.rect(rect_width, rect_height)

# Draw the semi-hexagonal section
# The base of the semi-hexagon coincides with the left portion of the rectangle's long (width) edge.
# We'll start at (0, rect_height/2) and build along the X axis.
# The semi-hexagon is a polyline with 4 points: base left, base right, tip, and mirrored tip

# Base edge start and end
base_start = (0, -rect_height/2)
base_end = (semi_hex_length, -rect_height/2)

# Hexagon "apex" points (above the base)
# For a semi-hexagon, the two top points are offset from the ends by a distance along X, and raised by the max_width along Y
# The top of the semi-hex segment is at base + (dx, +semi_hex_max_width)
# The 2D hexagon points (counter-clockwise):
# 1. base_start
# 2. base_end
# 3. base_end shifted up by (semi_hex_length/4, semi_hex_max_width)
# 4. base_start shifted up by (semi_hex_length/4, semi_hex_max_width)

# But for a 'semi-hexagon', we want a flat base with 3 segments up, like half a regular hexagon
# Let's mimic a regular hexagon split in half along a flat edge
# For a regular hexagon of width L, the height from base to top is (sqrt(3)/2)*L
# But we use 'semi_hex_max_width' as the perpendicular height

import math
# The three points of the semi-hexagon (besides base_start and base_end):
# We'll use a semi-hexagon with 3 segments above the base:
# From base_end, go at 60deg up-left
# From base_start, go at 120deg up-right
# The top point is at the midpoint of the base, raised by 'semi_hex_max_width'

mid_base_x = (base_start[0] + base_end[0]) / 2
mid_base_y = (base_start[1] + base_end[1]) / 2

top_point = (mid_base_x, base_start[1] + semi_hex_max_width)
left_point = (
    base_start[0] + semi_hex_length/4,
    base_start[1] + semi_hex_max_width * math.sin(math.radians(60))
)
right_point = (
    base_end[0] - semi_hex_length/4,
    base_end[1] + semi_hex_max_width * math.sin(math.radians(60))
)

# Create the semi-hexagon as a polyline
semi_hex_pts = [
    base_start,      # 0
    base_end,        # 1
    right_point,     # 2
    top_point,       # 3
    left_point,      # 4
]

# Add the semi-hexagon polygon to the sketch
sketch = sketch.polyline(semi_hex_pts).close()

# Combine (union) the rectangle and semi-hex section
# Use 'combine=True' in extrude to ensure a single solid
solid = sketch.extrude(extrude_height, combine=True)

# Export as STL
solid.val().exportStl("Const.stl")