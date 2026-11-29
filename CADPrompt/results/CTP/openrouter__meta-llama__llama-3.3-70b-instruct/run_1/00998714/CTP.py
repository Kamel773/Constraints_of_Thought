import cadquery as cq
result = cq.Workplane('XY').polygon(3, 0.929516).extrude(0.3).fillet(0.619677/2)
result.val().exportStl('CTP.stl')