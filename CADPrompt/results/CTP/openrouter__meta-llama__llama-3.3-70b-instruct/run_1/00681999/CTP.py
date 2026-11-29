import cadquery as cq

cq.Workplane('XY').rect(0.75, 0.5).extrude(0.25).faces('>Z').rect(0.25, 0.25).cutThruAll().val().exportStl('CTP.stl')