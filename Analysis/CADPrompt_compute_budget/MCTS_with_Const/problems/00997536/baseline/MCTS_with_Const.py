import cadquery as cq
import math

# Parameters
cyl_dia = 0.988192
cyl_height = 0.75
oct_dia = 0.79436
num_sides = 8

# Create base cylinder
result = cq.Workplane("XY").circle(cyl_dia/2).extrude(cyl_height)

# Calculate octagon vertex points
angle_step = 2 * math.pi / num_sides
radius = oct_dia / 2
points = [
    (
        radius * math.cos(i * angle_step),
        radius * math.sin(i * angle_step)
    ) for i in range(num_sides)
]

# Cut octagonal hole through cylinder
result = result.faces("<Z").workplane(centerOption="CenterOfMass").polyline(points).close().cutBlind(-cyl_height)

result.val().exportStl("MCTS_with_Const.stl")