import cadquery as cq
result = cq.Workplane('XY').rect(0.75, 0.75).extrude(0.1875)
result2 = cq.Workplane('XY').rect(0.1875, 0.75).translate((0.5625, 0, 0)).extrude(0.1875)
result = result.union(result2)
result.val().exportStl('CoV.stl')