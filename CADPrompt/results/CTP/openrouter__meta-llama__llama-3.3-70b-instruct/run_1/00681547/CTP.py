import cadquery as cq
result = cq.Workplane("XY").rect(0.043025, 0.985934).extrude(1.39258)
fillet_radius = (0.985934 - 0.563939) / 2
result = result.fillet(fillet_radius, True)
result.val().exportStl('CTP.stl')