import cadquery as cq

cq.Workplane('XY').circle(0.75).extrude(0.375).faces('>Z').hole(0.09375).faces('>Z').hole(0.05625).val().exportStl('CTP.stl')