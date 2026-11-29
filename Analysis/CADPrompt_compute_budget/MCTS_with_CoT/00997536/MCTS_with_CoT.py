import cadquery as cq
import math
base = cq.Workplane("XY").circle(0.988192 / 2)
cylinder = base.extrude(0.75)
oct_radius = 0.79436 / 2
num_sides = 8
vertices = [
    (
        oct_radius * math.cos(2 * math.pi * i / num_sides),
        oct_radius * math.sin(2 * math.pi * i / num_sides)
    )
    for i in range(num_sides)
]
# Use .moveTo() and .lineTo() to ensure wire is created
wp = cylinder.faces("+Z").workplane().moveTo(vertices[0][0], vertices[0][1])
for x, y in vertices[1:]:
    wp = wp.lineTo(x, y)
wp = wp.close()
result = wp.cutThruAll()
result.val().exportStl("MCTS_with_CoT.stl")