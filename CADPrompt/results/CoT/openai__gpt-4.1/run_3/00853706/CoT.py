import cadquery as cq
import math

# Base hexagon parameters
hex1_side = 1.15342
hex1_height = 0.249723

# Second hexagon parameters
hex2_side = 0.865066
hex2_height = 0.199778

# Third hexagon parameters
hex3_side = 0.576711
hex3_height = 0.099889

# Triangle parameters
triangle_effective_radius = 0.228054  # directly provided
triangle_height = 0.079911
triangle_sides = 3

# Helper function to calculate hexagon apothem (distance from center to side)
def hex_apothem(side):
    return side * math.sqrt(3) / 2

# Begin modeling
result = cq.Workplane("XY") \
    .polygon(6, 2 * hex_apothem(hex1_side)).extrude(hex1_height)

# 1st offset and rotate for 2nd hexagon (rotate 10 degrees)
result = result.faces("<Z").workplane(centerOption="CenterOfMass") \
    .transformed(rotate=(0, 0, 10)) \
    .polygon(6, 2 * hex_apothem(hex2_side)).extrude(hex2_height)

# 2nd offset and rotate for 3rd hexagon (rotate 25 degrees)
result = result.faces("<Z").workplane(centerOption="CenterOfMass") \
    .transformed(rotate=(0, 0, 25)) \
    .polygon(6, 2 * hex_apothem(hex3_side)).extrude(hex3_height)

# 3rd offset and rotate for triangle (rotate 45 degrees)
result = result.faces("<Z").workplane(centerOption="CenterOfMass") \
    .transformed(rotate=(0, 0, 45)) \
    .polygon(3, 2 * triangle_effective_radius).extrude(triangle_height)

# Export as STL
result.val().exportStl("CoT.stl")
