import cadquery as cq
import math

cyl_dia = 0.988192
cyl_height = 0.75
oct_dia = 0.79436
num_sides = 8

# Create the main cylinder
result = cq.Workplane("XY").circle(cyl_dia / 2).extrude(cyl_height)

# Calculate octagon points (vertices) on a circle of given diameter (across flats)
oct_radius = oct_dia / (2 * math.cos(math.pi / num_sides))
angle_step = 2 * math.pi / num_sides
points = [
    (
        oct_radius * math.cos(i * angle_step),
        oct_radius * math.sin(i * angle_step)
    )
    for i in range(num_sides)
]

# Cut octagonal hole through entire cylinder height
result = (
    result.faces(">Z")
    .workplane()
    .polyline(points)
    .close()
    .cutBlind(-cyl_height)
)

result.val().exportStl("MCTS_with_Const.stl")
