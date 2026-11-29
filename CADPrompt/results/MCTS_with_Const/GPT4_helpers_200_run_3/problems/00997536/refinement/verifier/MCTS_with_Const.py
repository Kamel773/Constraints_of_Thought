import cadquery as cq
import math
cyl_dia = 0.988192
cyl_height = 0.75
oct_dia = 0.79436
sides = 8
result = cq.Workplane("XY").circle(cyl_dia / 2).extrude(cyl_height)
oct_corner_dia = oct_dia / math.cos(math.pi / sides)
result = result.faces(">Z").workplane().polygon(sides, oct_corner_dia).cutThruAll()
result.val().exportStl("MCTS_with_Const.stl")