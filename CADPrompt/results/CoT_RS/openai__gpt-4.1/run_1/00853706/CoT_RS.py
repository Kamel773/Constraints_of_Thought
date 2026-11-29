import cadquery as cq
import math

# 1. Base hexagon
side1 = 1.15342
height1 = 0.249723
hex1_radius = side1 / (2 * math.sin(math.pi / 6))  # side / sin(π/6) = side / 0.5 = 2*side
hex1_radius = side1 / (2 * math.sin(math.pi / 6))
hex1_radius = side1 / 0.5
hex1_radius = 2 * side1  # so, hex1_radius = 2.30684

hex1 = (
    cq.Workplane("XY")
    .polygon(6, 2 * side1)  # CadQuery's polygon uses circumscribed radius
    .extrude(height1)
)

# 2. Second, smaller hexagon
side2 = 0.865066
height2 = 0.199778
hex2_radius = 2 * side2  # circumscribed radius
rotation2 = 10  # degrees, arbitrary, not a multiple of 60

hex2 = (
    cq.Workplane("XY")
    .workplane(offset=height1)
    .transformed(rotate=(0, 0, rotation2))
    .polygon(6, 2 * side2)
    .extrude(height2)
)

# 3. Third, even smaller hexagon
side3 = 0.576711
height3 = 0.099889
hex3_radius = 2 * side3
rotation3 = 23  # degrees, arbitrary, not a multiple of 60 or 10

hex3 = (
    cq.Workplane("XY")
    .workplane(offset=height1 + height2)
    .transformed(rotate=(0, 0, rotation3))
    .polygon(6, 2 * side3)
    .extrude(height3)
)

# 4. Triangle on top
# Given: effective radius calculated from the triangle's side length formula
# Circumscribed radius for an equilateral triangle with side s: R = s / (sqrt(3))
# But in CadQuery, polygon(n, radius) is the radius of the circumscribed circle
# We're given the effective radius already: 0.228054
triangle_radius = 0.228054
height4 = 0.079911
rotation4 = 47  # degrees, arbitrary

tri = (
    cq.Workplane("XY")
    .workplane(offset=height1 + height2 + height3)
    .transformed(rotate=(0, 0, rotation4))
    .polygon(3, 2 * triangle_radius)
    .extrude(height4)
)

# Combine all solids
final = hex1.union(hex2).union(hex3).union(tri)

# Export to STL
final.val().exportStl("CoT_RS.stl")