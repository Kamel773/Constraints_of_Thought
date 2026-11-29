import cadquery as cq
result = cq.Workplane('XY').rect(1.11043, 0.55953).extrude(1.0011)
result2 = cq.Workplane('XY').rect(1.27908, 0.619642).extrude(0.201835)
result = result.union(result2.translate((0, 1.0011, 0)).rotate(cq.Vector(0, 0, 1), 90))
result.val().exportStl('CoV.stl')