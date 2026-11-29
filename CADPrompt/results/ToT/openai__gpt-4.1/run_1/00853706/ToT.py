import cadquery as cq
import math

# Helper to get circumscribed radius from side length for regular polygon
# For a regular n-gon, radius = s / (2 * sin(pi/n)), where s = side length

def polygon_radius(side_length, n):
    return side_length / (2 * math.sin(math.pi / n))

# Parameters
gon1_sides = 6
side1 = 1.15342
height1 = 0.249723

side2 = 0.865066
height2 = 0.199778

side3 = 0.576711
height3 = 0.099889

triangle_sides = 3
# As per formula: r = s / (2*sin(pi/3)) = s / (2*(√3/2)) = s/√3
triangle_side = 0.395146  # Given r ≈ 0.228054, so s = r * sqrt(3) ≈ 0.228054 * 1.73205 = 0.395146
triangle_r = 0.228054
triangle_height = 0.079911

# Rotation angles (in degrees) so vertices don't align
rot1 = 0
rot2 = 10
rot3 = 20
rot4 = 30

# 1st hexagon
result = (
    cq.Workplane("XY")
    .polygon(gon1_sides, side1)
    .rotate((0,0,0), (0,0,1), rot1)
    .extrude(height1)
)

# 2nd hexagon on top, slightly rotated
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .polygon(gon1_sides, side2)
    .rotate((0,0,0), (0,0,1), rot2)
    .extrude(height2)
)

# 3rd hexagon on top, slightly rotated
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .polygon(gon1_sides, side3)
    .rotate((0,0,0), (0,0,1), rot3)
    .extrude(height3)
)

# Triangle on top, slightly rotated
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .polygon(triangle_sides, triangle_side)
    .rotate((0,0,0), (0,0,1), rot4)
    .extrude(triangle_height)
)

# Export as STL
result.val().exportStl("ToT.stl")