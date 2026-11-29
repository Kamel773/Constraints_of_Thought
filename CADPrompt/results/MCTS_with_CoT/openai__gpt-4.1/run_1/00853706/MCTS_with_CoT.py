import cadquery as cq
import math

# Hexagon side lengths and heights
hex1_side = 1.15342
hex1_height = 0.249723
hex2_side = 0.865066
hex2_height = 0.199778
hex3_side = 0.576711
hex3_height = 0.099889
triangle_effective_radius = 0.228054
triangle_height = 0.079911

# Helper to get polygon radius from side length
# For regular n-gon, radius = side/(2*sin(pi/n))
def polygon_radius(side, n):
    return side / (2 * math.sin(math.pi / n))

def triangle_radius_from_effective_radius(eff_radius):
    # For equilateral triangle, radius is just eff_radius
    return eff_radius

# Base hexagon
hex1_radius = polygon_radius(hex1_side, 6)
result = cq.Workplane("XY").polygon(6, 2*hex1_radius).extrude(hex1_height)

# Second hexagon, rotated so vertices don't align (e.g. 10 degrees)
hex2_radius = polygon_radius(hex2_side, 6)
result = result.faces(">Z").workplane().transformed(rotate=(0,0,10)).polygon(6, 2*hex2_radius).extrude(hex2_height)

# Third hexagon, rotated differently (e.g. 23 degrees)
hex3_radius = polygon_radius(hex3_side, 6)
result = result.faces(">Z").workplane().transformed(rotate=(0,0,23)).polygon(6, 2*hex3_radius).extrude(hex3_height)

# Triangle, rotated differently (e.g. 40 degrees)
triangle_radius = triangle_radius_from_effective_radius(triangle_effective_radius)
result = result.faces(">Z").workplane().transformed(rotate=(0,0,40)).polygon(3, 2*triangle_radius).extrude(triangle_height)

result.val().exportStl("MCTS_with_CoT.stl")