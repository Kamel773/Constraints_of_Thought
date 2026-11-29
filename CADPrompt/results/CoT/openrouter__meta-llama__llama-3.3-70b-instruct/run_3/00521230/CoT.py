from cadquery import cq

cylinder = (cq.Workplane('XY').cylinder(0.01131, 0.75).faces('>Z').fillet(0.001).faces('<Z').fillet(0.001))
hole1 = (cq.Workplane('XY').circle(0.007738).extrude(-0.1))
hole2 = (cq.Workplane('XY').circle(0.007738).extrude(-0.1))
hole3 = (cq.Workplane('XY').circle(0.007738).extrude(-0.1))
result = (cylinder - hole1.translate((0, 0, 0.75 - 0.004167)) - hole2.translate((0, 0, 0.004167)) - hole3.translate((0, 0, 0.75 - 0.06399))).rotate((0, 0, 0), (0, 1, 0), 90).translate((0, 0, 0))
result.val().exportStl("CoT.stl")