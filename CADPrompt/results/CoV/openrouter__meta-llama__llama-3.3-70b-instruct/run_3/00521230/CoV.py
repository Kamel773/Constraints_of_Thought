import cadquery as cq
result = cq.Workplane('XY').cylinder(0.01131,0.75)
result = result.faces('>Z').workplane().hole(0.007738)
result = result.faces('<Z').workplane().hole(0.007738, 0.004167)
result = result.faces('<Z').workplane(offset=0.06399).hole(0.007738)
result = result.faces('<Z').workplane(offset=0.123228).hole(0.007738)
result.val().exportStl('CoV.stl')