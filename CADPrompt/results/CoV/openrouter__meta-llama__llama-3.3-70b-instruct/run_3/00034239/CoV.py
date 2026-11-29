import cadquery as cq
result = cq.Workplane('XY').box(1.5, 1.2, 0.15)
result = result.faces('XY').workplane().hole(0.675/2)
result = result.faces('XY').workplane().hole(0.1968/2).translate((-.6,0,0))
result = result.faces('XY').workplane().hole(0.1968/2).translate((.6,0,0))
result.val().exportStl('CoV.stl')