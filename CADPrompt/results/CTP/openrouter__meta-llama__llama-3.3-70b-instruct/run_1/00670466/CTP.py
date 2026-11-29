import cadquery as cq
result = cq.Workplane('XY').polygon(3, 0.075378).extrude(0.188445)
result.val().exportStl('CTP.stl')