import cadquery as cq
import math

cyl_dia = 0.988192
cyl_height = 0.75
oct_dia = 0.79436
num_sides = 8

result = cq.Workplane("XY").circle(cyl_dia / 2).extrude(cyl_height)
apothem = oct_dia / 2
circumradius = apothem / math.cos(math.pi / num_sides)

result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .polygon(num_sides, 2 * circumradius)
    .cutBlind(cyl_height)
)

result.val().exportStl("MCTS_with_Const.stl")