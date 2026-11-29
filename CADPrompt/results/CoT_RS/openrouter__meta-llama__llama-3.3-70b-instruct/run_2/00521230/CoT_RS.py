from cadquery import cq

cylinder = cq.Workplane("XY").cylinder(0.01131, 0.75)

hole1 = cq.Workplane("XY").circle(0.007738).extrude(-0.1)
hole2 = cq.Workplane("XY").circle(0.007738).extrude(-0.1)
hole3 = cq.Workplane("XY").circle(0.007738).extrude(-0.1)

result = (cylinder - hole1.translate((0, 0, 0.7)) - hole2.translate((0.004167, 0, -0.35)) - hole3.translate((0.06399, 0, -0.35))).rotate((0, 0, 0), (1, 0, 0), 90).translate((0, 0, 0))

result.val().exportStl("CoT_RS.stl")