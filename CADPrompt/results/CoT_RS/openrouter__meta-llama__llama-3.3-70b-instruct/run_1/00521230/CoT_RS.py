from cadquery import cq

cylinder = (cq.Workplane("XY").circle(0.01131).extrude(0.75))
hole1 = (cq.Workplane("XY").circle(0.007738).extrude(0.75))
hole2 = (cq.Workplane("XY").circle(0.007738).extrude(0.75))
hole3 = (cq.Workplane("XY").circle(0.007738).extrude(0.75))
result = (cylinder - hole1.translate([0, 0, 0.75 - 0.004167]) - hole2.translate([0, 0, 0.004167]) - hole3.translate([0, 0, 0.75 - 0.06399]))
result = result.rotate([0, 0, 0], [0, 0, 1], 90)
result = result.translate([0, 0, -0.75/2])
result.val().exportStl("CoT_RS.stl")