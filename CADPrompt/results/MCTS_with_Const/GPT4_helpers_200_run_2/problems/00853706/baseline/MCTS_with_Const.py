import cadquery as cq
import math

# Hexagon parameters
side1 = 1.15342
height1 = 0.249723
side2 = 0.865066
height2 = 0.199778
side3 = 0.576711
height3 = 0.099889

# Triangle parameters
# Given effective radius ~0.228054, so let's use that to construct the triangle
tri_radius = 0.228054
tri_height = 0.079911

# Helper to get radius from hexagon side length: r = s / (2*sin(pi/6)) = s
# For regular polygon, radius = s / (2*sin(pi/n))
def polygon_radius(n, s):
    return s / (2 * math.sin(math.pi / n))

# Rotation angles (degrees) for misalignment
hex2_rot = 15
hex3_rot = 32
tri_rot = 19

# Base hexagon
result = cq.Workplane("XY").polygon(6, 2*polygon_radius(6, side1)).extrude(height1)

# Second hexagon, smaller, rotated, on top
result = result.faces("<Z").workplane(centerOption="CenterOfMass")\
    .polygon(6, 2*polygon_radius(6, side2)).rotate((0,0,0),(0,0,1),hex2_rot)\
    .extrude(height2)

# Third hexagon, even smaller, rotated, on top
result = result.faces("<Z").workplane(centerOption="CenterOfMass")\
    .polygon(6, 2*polygon_radius(6, side3)).rotate((0,0,0),(0,0,1),hex3_rot)\
    .extrude(height3)

# Top triangle, rotated, on top
result = result.faces("<Z").workplane(centerOption="CenterOfMass")\
    .polygon(3, 2*tri_radius).rotate((0,0,0),(0,0,1),tri_rot)\
    .extrude(tri_height)

result.val().exportStl("MCTS_with_Const.stl")