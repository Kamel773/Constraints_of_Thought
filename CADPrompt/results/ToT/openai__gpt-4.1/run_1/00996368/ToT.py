import cadquery as cq
import math

# Rectangle dimensions
rect_w = 0.399631
rect_h = 0.091591

# Semi-hexagon parameters
semihex_length = (2/3) * rect_w  # Along the bottom edge
semihex_max_w = 0.188808

# Extrude height
extrude_h = 0.133054

# Start a new workplane
wp = cq.Workplane("XY")

# Draw the rectangle (lower left at (0,0))
wp = wp.moveTo(0,0).lineTo(rect_w,0).lineTo(rect_w,rect_h).lineTo(0,rect_h).close()

# Semi-hexagon base: Attach to lower edge starting at (0,0) and extending to (semihex_length,0)
# The semi-hexagon will have 4 points: start, 2 vertices (hexagon sides), end
hex_side = semihex_length / 2  # Each side along x
# Calculate the 3 points: start, mid (offset in y), end
semihex_pts = [
    (0,0),
    (hex_side/2, -semihex_max_w/2),
    (hex_side + hex_side/2, -semihex_max_w/2),
    (semihex_length,0)
]

# Add the semi-hexagon with lines
wp = wp.moveTo(0,0)
wp = wp.lineTo(semihex_pts[1][0], semihex_pts[1][1])
wp = wp.lineTo(semihex_pts[2][0], semihex_pts[2][1])
wp = wp.lineTo(semihex_pts[3][0], semihex_pts[3][1])
wp = wp.close()

# Extrude
result = wp.extrude(extrude_h)

# Export
result.val().exportStl("ToT.stl")