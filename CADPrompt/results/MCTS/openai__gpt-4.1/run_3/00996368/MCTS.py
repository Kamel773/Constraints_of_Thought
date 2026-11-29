import cadquery as cq

# Dimensions
rect_width = 0.399631
rect_height = 0.091591
extrude_depth = 0.133054
semihex_length = (2/3) * rect_width  # 2/3 of rectangle's width
semihex_width = 0.188808

# Start a new workplane
wp = cq.Workplane("XY")

# Draw the rectangle (bottom left corner at (0,0))
rect = wp.moveTo(0, 0).rect(rect_width, rect_height, forConstruction=False)

# Semi-hexagon: attached to the long edge (width), starting at (0, rect_height)
# We'll build from (0, rect_height) to (semihex_length, rect_height)
# Center line: from (0, rect_height) to (semihex_length, rect_height)
# Semi-hexagon is 'above' the rectangle, with flat along rectangle's top
# The 'maximum width' is how far it extends out from the rectangle's top edge
# The semi-hexagon will have 3 segments (one half of a hexagon)

# Calculate the three top points of the semi-hexagon (relative to rectangle)
# The semi-hexagon base is (0, rect_height) to (semihex_length, rect_height)
# The mid-point is at (semihex_length/2, rect_height)

# For a regular hexagon, the distance from flat base to the opposite vertex is (sqrt(3)/2)*a, where a=semihex_length/3
# But since we have a semi-hexagon with max width defined, we will place the top vertices at semihex_width above the rectangle's top edge.

# The three points along the top of the semi-hexagon:
# Left: (0, rect_height)
# Top-left: (semihex_length/4, rect_height + semihex_width)
# Top: (semihex_length/2, rect_height + semihex_width)
# Top-right: (3*semihex_length/4, rect_height + semihex_width)
# Right: (semihex_length, rect_height)
# We'll connect those as a polyline.

# For a 'semi-hexagon', we want the three outer vertices of a regular hexagon, so let's use math to get those points.
import math

# Hexagon math: each segment is semihex_length/3
seg = semihex_length / 3

# The base: from (0, rect_height) to (semihex_length, rect_height)
# The three top points:
left = (0, rect_height)
first = (seg, rect_height)
second = (2*seg, rect_height)
right = (semihex_length, rect_height)

# Now, the three top points of a regular hexagon:
# The points above (seg, rect_height) and (2*seg, rect_height), offset by semihex_width
# A regular hexagon inscribed in a rectangle of width=semihex_length and height=semihex_width
# The top points are at:
# (seg/2, rect_height + semihex_width)
# (semihex_length/2, rect_height + semihex_width)
# (semihex_length - seg/2, rect_height + semihex_width)

pt1 = (0, rect_height)  # left base
pt2 = (seg/2, rect_height + semihex_width)  # left top
pt3 = (semihex_length/2, rect_height + semihex_width)  # center top
pt4 = (semihex_length - seg/2, rect_height + semihex_width)  # right top
pt5 = (semihex_length, rect_height)  # right base

# We'll build the combined profile as a polyline:
# Start at (0,0) → (rect_width,0) → (rect_width,rect_height) → (semihex_length, rect_height)
# → pt4 → pt3 → pt2 → (0, rect_height) → close to (0,0)

profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(rect_width, 0)
    .lineTo(rect_width, rect_height)
    .lineTo(semihex_length, rect_height)
    .lineTo(pt4[0], pt4[1])
    .lineTo(pt3[0], pt3[1])
    .lineTo(pt2[0], pt2[1])
    .lineTo(0, rect_height)
    .close()
)

# Extrude the combined profile
solid = profile.extrude(extrude_depth)

# Export as STL
solid.val().exportStl("MCTS.stl")