import cadquery as cq
result = cq.Workplane('XY').box(1.05,0.375, 0.9)
result = result.faces('<X').workplane().rect(0.6, 0.15).center(0, 0).extrude(-0.9)
result = result.faces('>X').workplane().rect(0.6, 0.15).center(0, 0).extrude(-0.9)
result.val().exportStl('CoV.stl')