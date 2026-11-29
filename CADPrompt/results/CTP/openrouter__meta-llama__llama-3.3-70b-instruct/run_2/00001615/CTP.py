import cadquery as cq

cq.Workplane('XY').circle(0.3).extrude(1.5).faces('>Z').rect(0.6, 0.235).extrude(-0.292).val().exportStl('CTP.stl')