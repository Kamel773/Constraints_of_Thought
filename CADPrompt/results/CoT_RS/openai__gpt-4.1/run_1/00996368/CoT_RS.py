import cadquery as cq

# Parameters
g_rect = 0.399631  # rectangle width (longer edge)
h_rect = 0.091591  # rectangle height
extrude_depth = 0.133054  # extrusion depth
semihex_len = (2/3) * g_rect  # semi-hexagon base length
semihex_max_width = 0.188808  # max width of semi-hex

# Start a new workplane
result = cq.Workplane("XY")

# 1. Draw the rectangle (left-bottom at (0,0))
result = result.moveTo(0, 0).rect(g_rect, h_rect, centered=False)

# 2. Draw the semi-hexagonal section attached to the lower (longer) edge
# The semi-hexagon starts at (0,0) and extends along X for semihex_len
# Its base is on the X-axis, with its 'height' (apex) at y = -semihex_max_width / 2

# Compute points for the semi-hexagon
# Semi-hexagon is half of a regular hexagon split along its 'horizontal diameter'
# A regular hexagon has internal angles 120°, so the half-hexagon will have 4 points
from math import cos, sin, radians

# Coordinates of hexagon points along the base (X axis)
start_x = 0
end_x = semihex_len
center_x = start_x + semihex_len / 2
center_y = 0
# Distance from center to vertex (hexagon radius)
R = semihex_max_width / 2
# Angles (in degrees) for the half-hexagon (flat side up): -90, -30, +30, +90
angles = [-90, -30, 30, 90]

# List of semi-hexagon points, starting from (start_x, 0)
semihex_points = []
for angle in angles:
    rad = radians(angle)
    x = center_x + R * cos(rad)
    y = center_y + R * sin(rad)
    semihex_points.append((x, y))

# Build the combined profile
profile = (cq.Workplane("XY")
           # Rectangle
           .moveTo(0, 0)
           .lineTo(g_rect, 0)
           .lineTo(g_rect, h_rect)
           .lineTo(0, h_rect)
           .close()
           # Semi-hexagon
           .moveTo(start_x, 0)
           .lineTo(semihex_points[0][0], semihex_points[0][1])
           .lineTo(semihex_points[1][0], semihex_points[1][1])
           .lineTo(semihex_points[2][0], semihex_points[2][1])
           .lineTo(semihex_points[3][0], semihex_points[3][1])
           .close()
)

# 3. Extrude the combined sketch
solid = profile.extrude(extrude_depth)

# 4. Export as STL
solid.val().exportStl("CoT_RS.stl")