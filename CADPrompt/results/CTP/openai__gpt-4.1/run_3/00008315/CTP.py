import cadquery as cq
result = cq.Workplane('XY').box(0.75, 0.0075, 0.075, combine=True)
result.val().exportStl('CTP.stl')