import cadquery as cq

# Parameters
total_width = 0.399631
rect_height = 0.091591
extrude_depth = 0.133054
hex_width = 0.188808
hex_length = (2/3) * total_width

# Start a new workplane
wp = cq.Workplane("XY")

# Draw the rectangle (base)
rect = wp.rect(total_width, rect_height)

# Define the starting point (lower left corner of rectangle)
start_x = -total_width / 2
start_y = -rect_height / 2

# Points for the semi-hexagonal section
# The semi-hexagon will be attached to the bottom edge, starting at (start_x, start_y)
# and extending hex_length to the right
p0 = (start_x, start_y)  # Start at left-bottom of rectangle
p1 = (start_x + hex_length, start_y)  # End of semi-hexagonal section along bottom

# The semi-hexagon will have 3 segments (half of a hexagon)
# We'll center the semi-hexagon vertically around the bottom edge
hx = hex_length
w = hex_width

# Find the three vertices of the semi-hexagon
# The semi-hexagon spans from p0 to p1 along x, and rises above to maximum width w
# Calculate points:
# p0: (start_x, start_y)
# p1: (start_x + hx, start_y)
# p2: (start_x + hx + (w/2)*tan(30deg), start_y + w/2)
# p3: (start_x + hx/2, start_y + w)
# p4: (start_x - (w/2)*tan(30deg), start_y + w/2)
# Then back to p0
import math
angle = math.radians(30)
dx = (w/2) / math.tan(angle)  # distance along x for the 30deg corners
# But actually, for a regular hexagon, the flat-to-flat width is w, and the points are spaced at 60 degrees.
# We'll build the semi-hexagon as 4 points: start, bottom-right, top-right, top, top-left

p_bottom_left = (start_x, start_y)
p_bottom_right = (start_x + hx, start_y)
p_top_right = (start_x + hx - (w/2) * math.tan(angle), start_y + w/2)
p_top = (start_x + hx/2, start_y + w)
p_top_left = (start_x + (w/2) * math.tan(angle), start_y + w/2)

# Build the combined profile: rectangle + semi-hexagon
sketch = (
    wp.moveTo(*p_bottom_left)
    .lineTo(*p_bottom_right)
    .lineTo(*p_top_right)
    .lineTo(*p_top)
    .lineTo(*p_top_left)
    .close()
)

# Add the remaining rectangle section (right side)
# The rectangle continues to the full width
p_rect_right_bottom = (start_x + total_width, start_y)
p_rect_right_top = (start_x + total_width, start_y + rect_height)
p_rect_left_top = (start_x, start_y + rect_height)

sketch = (
    sketch
    .moveTo(*p_bottom_right)
    .lineTo(*p_rect_right_bottom)
    .lineTo(*p_rect_right_top)
    .lineTo(*p_rect_left_top)
    .lineTo(*p_top_left)  # connect back to top-left of hex
    .close()
)

# Extrude
result = sketch.extrude(extrude_depth)

# Export to STL
result.val().exportStl("CoT.stl")