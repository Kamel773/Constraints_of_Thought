from cadquery import cq

cylinder = cq.Workplane("XY").circle(0.02262 / 2).extrude(0.75)
hole1 = cq.Workplane("XY").circle(0.015476 / 2).extrude(0.75)
hole2 = cq.Workplane("XY").circle(0.015476 / 2).extrude(0.75)
hole3 = cq.Workplane("XY").circle(0.015476 / 2).extrude(0.75)

assembly = (cylinder - hole1.translate((0, 0, 0.75 - 0.04167)) - hole2.translate((0.06399, 0, 0.004167)) - hole3.translate((0, 0, 0.123228)))
result = assembly.val().exportStl("Const.stl")