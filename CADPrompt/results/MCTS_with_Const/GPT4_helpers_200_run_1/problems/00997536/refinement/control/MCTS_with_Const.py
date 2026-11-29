import cadquery as cq
import math

cylinder_diameter = 0.988192
cylinder_height = 0.75
octagon_diameter = 0.79436
num_sides = 8

result = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

octagon_radius = octagon_diameter / 2
angle_step = 2 * math.pi / num_sides
octagon_pts = [
    (
        octagon_radius * math.cos(i * angle_step + math.pi / 8),
        octagon_radius * math.sin(i * angle_step + math.pi / 8)
    ) for i in range(num_sides)
]

result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .polyline(octagon_pts)
    .close()
    .cutBlind(-cylinder_height)
)

result.val().exportStl("MCTS_with_Const.stl")
