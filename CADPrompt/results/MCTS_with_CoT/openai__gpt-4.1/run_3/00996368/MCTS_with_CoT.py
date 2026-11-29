import cadquery as cq

# Parameters
rect_width = 0.399631
rect_height = 0.091591
extrude_depth = 0.133054
semihex_length = (2/3) * rect_width
semihex_maxwidth = 0.188808

# Start sketching on XY plane
wp = cq.Workplane("XY")

# Draw the rectangle (bottom left at (0,0))
rect = wp.moveTo(0, 0).rect(rect_width, rect_height, centered=False)

# Construct points for the semi-hexagonal section
# Attach to bottom edge (y=0), from left (x=0) to x=semihex_length
# The semi-hexagon is half a regular hexagon (top half), attached below the rectangle
# Center of the hexagon arc is below the rectangle
# Distance from rectangle base to semihex arc center is semihex_maxwidth/2
hex_radius = semihex_maxwidth / 2
semihex_start = (0, 0)
semihex_end = (semihex_length, 0)
center_x = semihex_length / 2
center_y = -hex_radius

# Calculate the three points along the semi-hexagon (top three vertices of a regular hexagon)
import math
points = []
for i in range(3):
    angle_deg = 120 - i*60  # 120, 60, 0 degrees for top three points
    angle_rad = math.radians(angle_deg)
    x = center_x + hex_radius * math.cos(angle_rad)
    y = center_y + hex_radius * math.sin(angle_rad)
    points.append((x, y))

# Build a closed wire for the combined sketch
# Start from (0,0), move along bottom edge to (semihex_length,0),
# then along the 3 hex points, then back to (0,0), then complete the rectangle
sketch = (
    wp.moveTo(0, 0)
    .lineTo(semihex_length, 0)
    .lineTo(points[2][0], points[2][1])
    .lineTo(points[1][0], points[1][1])
    .lineTo(points[0][0], points[0][1])
    .lineTo(0, 0)
    .moveTo(0, 0)
    .lineTo(0, rect_height)
    .lineTo(rect_width, rect_height)
    .lineTo(rect_width, 0)
    .lineTo(semihex_length, 0)
)

# Make face and extrude
result = sketch.close().consolidateWires().extrude(extrude_depth)

result.val().exportStl("MCTS_with_CoT.stl")