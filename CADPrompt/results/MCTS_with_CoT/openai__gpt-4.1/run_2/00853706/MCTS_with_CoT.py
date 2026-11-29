import cadquery as cq
import math

# Hexagon 1 parameters
hex1_side = 1.15342
hex1_height = 0.249723
# Hexagon 2 parameters
hex2_side = 0.865066
hex2_height = 0.199778
# Hexagon 3 parameters
hex3_side = 0.576711
hex3_height = 0.099889
# Triangle parameters
tri_radius = 0.228054
tri_height = 0.079911

# Helper to sketch a regular polygon given side length, number of sides, and rotation in degrees
def regular_polygon(wp, num_sides, side_length, rotation_deg=0):
    radius = side_length / (2 * math.sin(math.pi / num_sides))
    angles = [math.radians(rotation_deg + i * 360 / num_sides) for i in range(num_sides)]
    pts = [
        (radius * math.cos(a), radius * math.sin(a))
        for a in angles
    ]
    return wp.polyline(pts + [pts[0]])

# Step 1: Base hexagon
result = cq.Workplane("XY")
result = regular_polygon(result, 6, hex1_side)
# Step 2: Extrude base hexagon
result = result.close().extrude(hex1_height)

# Step 3: Second hexagon, on top face, rotated
second_hex_rotation = 15
result = result.faces('>Z').workplane()
result = regular_polygon(result, 6, hex2_side, second_hex_rotation)
result = result.close().extrude(hex2_height)

# Third hexagon, on top face, further rotated
third_hex_rotation = 30
result = result.faces('>Z').workplane()
result = regular_polygon(result, 6, hex3_side, third_hex_rotation)
result = result.close().extrude(hex3_height)

# Triangle, on top face, rotated for misalignment
triangle_rotation = 23
result = result.faces('>Z').workplane()
angles = [math.radians(triangle_rotation + i * 120) for i in range(3)]
tri_pts = [
    (tri_radius * math.cos(a), tri_radius * math.sin(a))
    for a in angles
]
result = result.polyline(tri_pts + [tri_pts[0]]).close().extrude(tri_height)

result.val().exportStl("MCTS_with_CoT.stl")