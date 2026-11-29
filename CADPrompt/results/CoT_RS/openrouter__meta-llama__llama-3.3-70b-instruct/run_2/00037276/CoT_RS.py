from cadquery import cq

cq.Workplane("XY").circle(0.485133 / 2).circle(0.157385 / 2).moveTo((0.993343 - (0.485133+ 0.157385)) / 2, 0).lineTo((0.993343 - (0.485133+ 0.157385)) / 2, 0.157385).threePointArc((0, 0.157385), (0.485133/ 2 + 0.157385 /2, 0)).lineTo((0.993343 - (0.485133+ 0.157385)) / 2 +0.485133, 0).close().extrude(0.243343).val().exportStl("CoT_RS.stl")