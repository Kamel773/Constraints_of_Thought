import cadquery as cq
import math
# Rectangle dimensions
rect_width = 0.399631
rect_height = 0.091591
# Semi-hexagonal section parameters
hex_length = (2/3) * rect_width  # 2/3 of rectangle length
hex_width = 0.188808  # maximum width (perpendicular from rectangle edge)
# Base rectangle lower left corner at (0, 0)
# Rectangle lower left corner: (0, 0)
# Rectangle upper left: (0, rect_height)
# Rectangle lower right: (rect_width, 0)
# Rectangle upper right: (rect_width, rect_height)
# Semi-hexagonal section: attached to bottom edge, starting from (0,0), extending to (hex_length,0)
# The semi-hexagon is 3 vertices, i.e., half a regular hexagon (3 segments)
# To create the semi-hexagon, construct points from (0,0) to (hex_length,0) with 3 edges, protruding downward
# Center of the base of semi-hexagon is at the midpoint of (0,0) and (hex_length,0)
center_x = hex_length / 2
center_y = 0
radius = hex_width / 2  # The distance from the base edge to the furthest semi-hexagon point
# Hexagon angles (relative to base): 0°, -60°, -120°, i.e., bottom half
angles = [0, -60, -120]  # degrees
# Calculate the 3 semi-hexagon points
semi_hex_points = []
for angle in angles:
    rad = math.radians(angle)
    x = center_x + radius * math.cos(rad)
    y = center_y + radius * math.sin(rad)
    semi_hex_points.append((x, y))
# The semi-hexagon section will connect from (0,0) to the first point, then to second, third, then to (hex_length,0)
# Now, define the full wire profile
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(rect_width, 0)
    .lineTo(rect_width, rect_height)
    .lineTo(0, rect_height)
    .close()
)
# Now, create the semi-hexagonal section as a wire
semi_hex = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(semi_hex_points[0][0], semi_hex_points[0][1])
    .lineTo(semi_hex_points[1][0], semi_hex_points[1][1])
    .lineTo(semi_hex_points[2][0], semi_hex_points[2][1])
    .lineTo(hex_length, 0)
    .close()
)
# Combine the rectangle and the semi-hexagonal section using a union of wires
combined = (
    cq.Workplane("XY")
    .add(profile.ctx.pendingWires[0])
    .add(semi_hex.ctx.pendingWires[0])
    .consolidateWires()
    .close()
)
# Extrude the combined profile
result = combined.extrude(0.133054)
result.val().exportStl("MCTS_with_Const.stl")