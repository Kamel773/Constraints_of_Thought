import cadquery as cq
result = cq.Workplane().rect(0.051687, 0.120604).extrude(0.01).faces('>Z').rect(0.051687, 0.120604).extrude(0.74)
result = result.faces('>Z').wedge(0.120604, 0.051687, 0.74, -0.060312, 0.74, 0.060312, 0.74)
result.val().exportStl('CTP.stl')