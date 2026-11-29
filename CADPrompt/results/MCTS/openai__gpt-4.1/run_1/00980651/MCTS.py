import cadquery as cq
import math

# Parameters
hex_side = 1.47802
hex_sides = 6
hex_height = 0.5
cyl_diameter = 1.2
cyl_radius = cyl_diameter / 2
cyl_height = hex_height / 2  # 0.25 units

# Calculate the distance from center to a vertex (circumradius) of hexagon
circumradius = hex_side / (2 * math.sin(math.pi / hex_sides))

# 1. Sketch hexagon and extrude
hexagon = (
    cq.Workplane("XY")
    .polygon(hex_sides, 2 * circumradius)
    .extrude(hex_height)
)

# 2. Sketch and extrude cylinder on top face
cylinder = (
    hexagon
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# 3. Export the result
cylinder.val().exportStl("MCTS.stl")