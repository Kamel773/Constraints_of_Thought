import cadquery as cq
import math

# Base hexagon parameters
base_hex_side = 1.15342
base_hex_height = 0.249723

# Second hexagon parameters
second_hex_side = 0.865066
second_hex_height = 0.199778
second_hex_rotation_deg = 10  # degrees

# Third hexagon parameters
third_hex_side = 0.576711
third_hex_height = 0.099889
third_hex_rotation_deg = 23  # degrees

# Triangle parameters
# Effective radius = side / (2 * sin(pi/3))
triangle_side = 0.228054 * 2 * math.sin(math.pi / 3)  # Reverse-calculate side from effective radius
triangle_radius = 0.228054
triangle_height = 0.079911
triangle_rotation_deg = 42  # degrees

# Helper function: create a regular polygon (n sides, side length, centered at origin)
def polygon_wire(sides, side_length):
    radius = side_length / (2 * math.sin(math.pi / sides))
    return cq.Workplane("XY").polygon(sides, 2*radius*math.sin(math.pi/sides))

# Start modeling
result = (
    # 1. Base hexagon
    cq.Workplane("XY")
    .polygon(6, base_hex_side / math.sin(math.pi / 6))
    .extrude(base_hex_height)
)

# 2. Second hexagon, on top, rotated
result = (
    result
    .faces('>Z').workplane()
    .transformed(rotate=(0, 0, second_hex_rotation_deg))
    .polygon(6, second_hex_side / math.sin(math.pi / 6))
    .extrude(second_hex_height)
)

# 3. Third hexagon, on top, rotated again
result = (
    result
    .faces('>Z').workplane()
    .transformed(rotate=(0, 0, third_hex_rotation_deg))
    .polygon(6, third_hex_side / math.sin(math.pi / 6))
    .extrude(third_hex_height)
)

# 4. Triangle, on top, rotated
result = (
    result
    .faces('>Z').workplane()
    .transformed(rotate=(0, 0, triangle_rotation_deg))
    .polygon(3, 2*triangle_radius*math.sin(math.pi/3))
    .extrude(triangle_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")