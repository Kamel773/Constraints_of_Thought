import cadquery as cq
result = cq.Workplane('XY').rect(0.75, 0.5).extrude(0.25)
result = result.union(cq.Workplane('XY').rect(0.5, 0.5).translate((0.125, 0.5, 0)).extrude(0.25))
result = result.union(cq.Workplane('XY').rect(0.25, 0.5).translate((0.25, 0.5 + 0.25, 0)).extrude(0.25))
result = result.translate((0.375,0.25,-0.020659))
result.val().exportStl('CoV.stl')