import cadquery as cq
result = cq.Workplane('XY').box(0.75, 0.5,0.75)
result = result.faces('>Z').workplane().rect(0.25, 0.5).extrude(-0.25)
result.val().exportStl('CoV.stl')