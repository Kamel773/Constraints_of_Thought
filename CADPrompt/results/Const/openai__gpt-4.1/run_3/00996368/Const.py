import cadquery as cq

# Parameters (from constraints)
rect_width = 0.399631
rect_height = 0.091591
semihex_attach_length = (2/3) * rect_width  # 2/3 of rectangle width
semihex_max_width = 0.188808
extrude_thickness = 0.133054

# Start a new workplane
wp = cq.Workplane("XY")

# Draw base rectangle (centered at origin for convenience)
# We'll use lower left corner at (0, 0) for easier construction
rect = wp.moveTo(0, 0).rect(rect_width, rect_height, forConstruction=False)

# Coordinates for the rectangle
# Lower left: (0, 0)
# Lower right: (rect_width, 0)
# Upper right: (rect_width, rect_height)
# Upper left: (0, rect_height)

# Semi-hexagon attached to lower edge (y = 0), starting at (0,0)
# It extends for semihex_attach_length along x, and protrudes below y=0 by semihex_max_width

# For a semi-hexagon: draw 4 points along the lower edge:
# - Start at (0,0)
# - Move along x for semihex_attach_length (point 1 -> point 2)
# - Go down at 120deg from point 2 (point 3)
# - Go straight left (point 4)
# - Go up at 120deg to return to (0,0) (close)
# But a regular semi-hexagon is a straight edge with two 120deg angles and a bottom edge
# So we construct the bottom as three segments, each length = semihex_attach_length / 2

import math

hex_edge = semihex_attach_length / 2  # Each segment of the semi-hexagon

# Points for the combined profile
# Start at lower left
p0 = (0, 0)
# Lower right of semihex base
p1 = (semihex_attach_length, 0)
# First bottom segment (right)
p2 = (semihex_attach_length + hex_edge * math.cos(math.radians(120)),
      hex_edge * math.sin(math.radians(120)))
# Middle bottom point
p3 = (semihex_attach_length / 2, -semihex_max_width)
# Left bottom segment
p4 = (0 - hex_edge * math.cos(math.radians(120)),
      hex_edge * math.sin(math.radians(120)))

# Now continue up along p0, then around the rectangle
p5 = (0, 0)  # Back to p0
p6 = (0, rect_height)
p7 = (rect_width, rect_height)
p8 = (rect_width, 0)

# The combined closed profile (counter-clockwise for CQ)
profile_pts = [
    p0, p1, p2, p3, p4, p0, p6, p7, p8, p1
]

# Build the profile
result = (
    cq.Workplane("XY")
    .polyline(profile_pts[:-4]) # The semi-hexagon bottom
    .close()
    .polyline([p0, p6, p7, p8, p1]) # Rectangle
    .close()
    .consolidateWires() # Ensure one closed profile
    .toPending()
    .extrude(extrude_thickness)
)

# Save to STL
result.val().exportStl("Const.stl")