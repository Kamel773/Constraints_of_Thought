import cadquery as cq

cq.Workplane('XY').rect(1.30586, 0.616516).faces('>Z').wedge(1.30586, 0.639244).faces('<Z').rect(0.019678, 0.101205, forConstruction=True).faces('<Z').rect(0.019678, 0.101205, center=True).cutThruAll().mirror('X').rect(0.019678, 0.101205, center=True).cutThruAll().extrude(0.023051).val().exportStl('CTP.stl')