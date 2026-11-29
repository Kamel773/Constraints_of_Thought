import cadquery as cq

cq.Workplane('XY').rect(1.5, 0.004152).extrude(0.720946).fillet(0.0001).val().exportStl('CTP.stl')