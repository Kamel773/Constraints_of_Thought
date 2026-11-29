import cadquery as cq
result = cq.Workplane('XY').polygon(6, 1.50001).extrude(0.409382)
result2 = result.faces('<Z').workplane().rect(0.867904, 0.867904).rotate(cq.Vector(1, 0, 0), 45).extrude(0.272921)
result = result.union(result2)
result.val().exportStl('CoV.stl')