import cadquery as cq
import math

# Parameters
desk_length = 0.5
# Height such that rectangle corners trimmed makes regular octagon
# For regular octagon inscribed in rectangle, height = length / cos(pi/8)
desk_width = 0.433013
surface_thickness = 0.125
hex_diameter = 0.5
hex_radius = hex_diameter / 2
leg_height = 0.75

# Amount to trim from each rectangle corner to form octagon:
# Find offset so the resulting surface is a regular octagon
# For a regular octagon inscribed in a rectangle, offset = (side - side / sqrt(2)) / 2
trim_x = (desk_length - desk_length / math.sqrt(2)) / 2
trim_y = (desk_width - desk_width / math.sqrt(2)) / 2

# Step 1: Draw rectangle
wp = cq.Workplane("XY").rect(desk_length, desk_width)

# Step 2: Cut out four right triangles from corners to make octagon
# One method: Draw the octagon as a polygon with 8 vertices
oct_vertices = []
for i in range(8):
    angle = math.radians(22.5 + 45 * i)
    rx = (desk_length / 2 - trim_x) * math.cos(angle)
    ry = (desk_width / 2 - trim_y) * math.sin(angle)
    oct_vertices.append((rx, ry))
wp = cq.Workplane("XY").polyline(oct_vertices).close()

# Step 3: Extrude surface
surface = wp.extrude(surface_thickness)

# Find centers for hexagonal legs (on opposite short ends)
offset_y = (desk_width / 2 - trim_y)
hex1_center = (0, offset_y, surface_thickness)
hex2_center = (0, -offset_y, surface_thickness)
# The hexagons will be extruded from the surface upwards

# Add first hexagonal leg
hex1 = (
    cq.Workplane("XY")
    .center(hex1_center[0], hex1_center[1])
    .polygon(6, hex_diameter)
    .extrude(leg_height)
)

# Add second hexagonal leg
hex2 = (
    cq.Workplane("XY")
    .center(hex2_center[0], hex2_center[1])
    .polygon(6, hex_diameter)
    .extrude(leg_height)
)

# Combine all parts
result = surface.union(hex1).union(hex2)

# Export the solid
result.val().exportStl("MCTS_with_CoT.stl")