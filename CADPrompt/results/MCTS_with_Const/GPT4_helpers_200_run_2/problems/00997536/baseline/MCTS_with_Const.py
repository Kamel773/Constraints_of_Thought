import cadquery as cq
import math

cyl_dia = 0.988192
cyl_height = 0.75
oct_dia = 0.79436
num_sides = 8

result = cq.Workplane("XY").circle(cyl_dia / 2).extrude(cyl_height)

oct_radius = oct_dia / 2
angle_step = 2 * math.pi / num_sides
points = [
    (
        oct_radius * math.cos(i * angle_step),
        oct_radius * math.sin(i * angle_step)
    )
    for i in range(num_sides)
]

# The .polyline() needs to be followed by .close() to create a closed wire/face before cutting
result = (
    result.faces("+Z")
    .workplane()
    .polyline(points)
    .close()
    .cutBlind(-cyl_height)
)

result.val().exportStl("MCTS_with_Const.stl")