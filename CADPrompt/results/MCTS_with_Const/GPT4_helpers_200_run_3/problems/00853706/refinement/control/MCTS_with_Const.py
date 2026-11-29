import cadquery as cq
import math

# Parameters
hex1_side = 1.15342
hex1_height = 0.249723
hex2_side = 0.865066
hex2_height = 0.199778
hex3_side = 0.576711
hex3_height = 0.099889
tri_radius = 0.228054
tri_height = 0.079911

# Rotation angles (degrees)
hex2_rot = 10
hex3_rot = 23
tri_rot = 37

# Helper: side_length to circumradius for n-gon
# Circumradius R = s / (2 * sin(pi/n))
def side_to_circumradius(s, n):
    return s / (2 * math.sin(math.pi / n))

def polygon_on_face(obj, n_sides, side_length, rotation_deg, height):
    radius = side_to_circumradius(side_length, n_sides)
    # Go to top face, rotate, draw polygon, extrude
    return (
        obj.faces('>Z')
        .workplane(centerOption='CenterOfMass')
        .transformed(rotate=(0, 0, rotation_deg))
        .polygon(n_sides, 2 * radius * math.sin(math.pi / n_sides))
        .extrude(height)
    )

# Start with base hexagon
hex1_radius = side_to_circumradius(hex1_side, 6)
result = (
    cq.Workplane('XY')
    .polygon(6, 2 * hex1_radius * math.sin(math.pi / 6))
    .extrude(hex1_height)
)

# Second hexagon on top, rotated
result = polygon_on_face(result, 6, hex2_side, hex2_rot, hex2_height)

# Third hexagon on top, rotated
result = polygon_on_face(result, 6, hex3_side, hex3_rot, hex3_height)

# Triangle on top, rotated
# The request gives an effective radius. Use it directly for a triangle.
# The polygon() API expects the polygon's "diameter" (distance between two farthest vertices), which is 2*radius*sin(pi/n), n=3
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .transformed(rotate=(0, 0, tri_rot))
    .polygon(3, 2 * tri_radius * math.sin(math.pi / 3))
    .extrude(tri_height)
)

result.val().exportStl("MCTS_with_Const.stl")
