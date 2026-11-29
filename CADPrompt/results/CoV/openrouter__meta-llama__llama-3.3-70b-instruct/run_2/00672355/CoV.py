import cadquery as cq
result = cq.Workplane('XY').circle(0.95/2).extrude(0.475)
result = result.faces('>Z').workplane().rect(0.76, 0.7).extrude(0.0275).faces('>Z').workplane().rect(0.76, 0.7).extrude(0.2375)
result.val().exportStl('CoV.stl')