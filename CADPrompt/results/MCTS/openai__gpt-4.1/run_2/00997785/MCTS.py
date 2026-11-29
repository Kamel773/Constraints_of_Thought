import cadquery as cq
import math

# Parameters
hex_side = 1.50001
hex_height = 0.409382
square_side = 0.867904
square_height = 0.272921
square_rotation_deg = 45

# 1. Sketch and extrude the base hexagon
tier = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_side * math.cos(math.pi/6))  # Circumradius = side / (2*sin(pi/6)) = side
    .extrude(hex_height)
)

# 2. Sketch the square, rotate by 45 deg, and extrude on top of the hexagon
# Calculate square's lower Z position (on top of hexagon)
square_sketch = (
    cq.Workplane("XY")
    .workplane(offset=hex_height)
    .rect(square_side, square_side)
    .rotate((0,0,0), (0,0,1), square_rotation_deg)
    .extrude(square_height)
)

# 3. Combine tiers
result = tier.union(square_sketch)

# Export as STL
result.val().exportStl("MCTS.stl")