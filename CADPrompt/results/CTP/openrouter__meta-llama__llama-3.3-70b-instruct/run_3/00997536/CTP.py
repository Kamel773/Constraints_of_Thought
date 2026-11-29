import cadquery as cq
result = cq.Workplane('XY').circle(0.494096).extrude(0.75) - cq.Workplane('XY').polygon(8, 0.39718).extrude(-0.75)
result.val().exportStl('CTP.stl')