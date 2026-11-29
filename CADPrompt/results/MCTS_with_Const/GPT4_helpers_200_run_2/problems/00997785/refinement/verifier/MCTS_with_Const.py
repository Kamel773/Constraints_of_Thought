import cadquery as cq
import math

# Hexagon parameters
hex_side = 1.50001
hex_height = 0.409382

# The apothem a = s / (2 * tan(pi/n)). For polygon() in CadQuery, the 'radius' is the distance from center to vertex, which is s / (2*sin(pi/n))
hex_radius = hex_side / (2 * math.sin(math.pi / 6))  # pi/6 = 30 degrees

# Create base hexagon, centered at (0,0), extruded upward by exact height
result = (
    cq.Workplane('XY')
    .polygon(6, hex_radius * 2)  # polygon(n, diameter)
    .extrude(hex_height)
)

# Square parameters
sq_side = 0.867904
sq_height = 0.272921

# On the top face, draw a square rotated 45deg, then extrude
# To ensure the square is rotated, use workplane().transformed(rotate=(0,0,45))
result = (
    result
    .faces('>Z').workplane(centerOption='CenterOfMass').transformed(rotate=(0,0,45))
    .rect(sq_side, sq_side)
    .extrude(sq_height)
)

result.val().exportStl("MCTS_with_Const.stl")
