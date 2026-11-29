import cadquery as cq

cq.Workplane('XY').circle(0.75).extrude(0.1).faces('>Z').hole(0.0562).edges().fillet(0.01).val().exportStl('CTP.stl')