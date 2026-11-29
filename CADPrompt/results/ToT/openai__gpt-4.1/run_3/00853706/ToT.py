import cadquery as cq
import math

# Parameters
gap = 0  # No gap between layers

# Hexagon 1 (base)
hex1_side = 1.15342
hex1_height = 0.249723

# Hexagon 2
hex2_side = 0.865066
hex2_height = 0.199778
hex2_rot = 360/12  # 30 degrees offset

# Hexagon 3
hex3_side = 0.576711
hex3_height = 0.099889
hex3_rot = 360/18  # 20 degrees offset

# Triangle
# Given effective radius, or calculate from side length formula:
# Radius = side / (2 * sin(pi/3)) = side / sqrt(3)
tri_radius = 0.228054
tri_height = 0.079911
tri_rot = 17  # arbitrary small offset

# Utility to make regular polygon
def regular_polygon(workplane, sides, side_length, rotation=0):
    angle = math.pi / sides
    radius = side_length / (2 * math.sin(math.pi / sides))
    return workplane.polygon(sides, 2*radius * math.sin(math.pi / sides)).rotate((0,0,0), (0,0,1), rotation)

# Build up the stack
result = cq.Workplane("XY")\
    .polygon(6, 2 * (hex1_side / (2 * math.sin(math.pi/6))) * math.sin(math.pi/6))\
    .extrude(hex1_height)

# Second hexagon, offset, on top
result = result.faces("<Z").workplane(centerOption='CenterOfMass')\
    .polygon(6, 2 * (hex2_side / (2 * math.sin(math.pi/6))) * math.sin(math.pi/6)).rotate((0,0,0),(0,0,1), hex2_rot)\
    .extrude(hex2_height)

# Third hexagon
result = result.faces("<Z").workplane(centerOption='CenterOfMass')\
    .polygon(6, 2 * (hex3_side / (2 * math.sin(math.pi/6))) * math.sin(math.pi/6)).rotate((0,0,0),(0,0,1), hex3_rot)\
    .extrude(hex3_height)

# Triangle
result = result.faces("<Z").workplane(centerOption='CenterOfMass')\
    .polygon(3, 2 * tri_radius).rotate((0,0,0),(0,0,1), tri_rot)\
    .extrude(tri_height)

# Export STL
result.val().exportStl("ToT.stl")