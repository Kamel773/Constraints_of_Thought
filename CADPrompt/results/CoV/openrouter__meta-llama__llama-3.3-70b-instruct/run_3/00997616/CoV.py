import cadquery as cq

cq.Workplane("XY").rect(1.30586, 0.616516).faces('<Z').wedge((1.25576 - 0.616516)/2, 1.30586).faces('>Z').rect(0.019678, 0.101205, centered = [True, False]).cutThruAll().faces">Z").rect(0.019678, 0.101205, centered = [False, False]).cutThruAll().extrude(0.023051).rotate((0,0,1), (0,0,0), -90).translate((0.605354, -0.75, 0)).val().exportStl("CoV.stl")