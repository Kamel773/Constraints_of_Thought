import cadquery as cq

cq.Workplane('XY').rect(0.75, 0.75).extrude(0.16071).faces('>Z').fillet(0.05).faces('<Z').circle(0.375).extrude(-0.16071).cut(cq.Workplane('XY').circle(0.133929).extrude(0.16071)).val().exportStl('CTP.stl')