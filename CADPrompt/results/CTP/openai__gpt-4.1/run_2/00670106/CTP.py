import cadquery as cq
result = cq.Workplane('XY').cylinder(0.440903, 0.75, centered=True)
result.val().exportStl('CTP.stl')