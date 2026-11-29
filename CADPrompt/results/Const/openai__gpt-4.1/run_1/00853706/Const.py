import cadquery as cq
import math

# Parameters
hex1_side = 1.15342
hex1_height = 0.249723
hex2_side = 0.865066
hex2_height = 0.199778
hex3_side = 0.576711
hex3_height = 0.099889
tri_radius = 0.228054  # Circumscribed radius
tri_height = 0.079911

# Helper: get polygon from side length and number of sides, centered at origin
def polygon_from_side_length(sides, side_length):
    # Radius of circumscribed circle
    radius = side_length / (2 * math.sin(math.pi / sides))
    return cq.Workplane("XY").polygon(sides, 2*radius*math.sin(math.pi/sides))

# Step 1: Base hexagon at z=0
hex1 = (
    cq.Workplane("XY")
    .polygon(6, hex1_side / math.sin(math.pi/6))  # CadQuery's polygon takes circumscribed diameter, so side/sin(pi/n)
)

# Step 2: Extrude base
hex1_solid = hex1.extrude(hex1_height)

# Step 3: Second hexagon, rotated 10 deg, at top of base
hex2_z = hex1_height
hex2 = (
    cq.Workplane("XY")
    .workplane(offset=hex2_z)
    .polygon(6, hex2_side / math.sin(math.pi/6))
    .rotate((0,0,0), (0,0,1), 10)
)

# Step 4: Extrude second hexagon
hex2_solid = hex2.extrude(hex2_height)

# Step 5: Third hexagon, rotated 23 deg, at top of second
hex3_z = hex1_height + hex2_height
hex3 = (
    cq.Workplane("XY")
    .workplane(offset=hex3_z)
    .polygon(6, hex3_side / math.sin(math.pi/6))
    .rotate((0,0,0), (0,0,1), 23)
)

# Step 6: Extrude third hexagon
hex3_solid = hex3.extrude(hex3_height)

# Step 7: Triangle, circumscribed radius, rotated 37 deg, at top of third
tri_z = hex1_height + hex2_height + hex3_height
triangle = (
    cq.Workplane("XY")
    .workplane(offset=tri_z)
    .polygon(3, 2*tri_radius)
    .rotate((0,0,0), (0,0,1), 37)
)

# Step 8: Extrude triangle
triangle_solid = triangle.extrude(tri_height)

# Combine all layers
result = hex1_solid.union(hex2_solid).union(hex3_solid).union(triangle_solid)

# Export
result.val().exportStl("Const.stl")