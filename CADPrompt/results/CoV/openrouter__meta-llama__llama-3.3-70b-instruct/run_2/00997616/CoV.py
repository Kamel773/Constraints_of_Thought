import cadquery as cq
result = cq.Workplane("XY").rect(1.30586, 0.616516)
result = result.faces("<Z").wedge(0, 0.63924, 1.30586)
result = result.faces(">Z").rect(0.019678, 0.101205, mode = 's').translate((0, -0.616516, 0)).cutThruAll()
result = result.faces(">Z").rect(0.019678, 0.101205, mode = 's').translate((1.30586 - 0.019678, -0.616516, 0)).cutThruAll()
result = result.extrude(0.023051)
result = result.rotate((0, 0, 1), -90).translate((0.605354, -0.75, 0))
result.val().exportStl("CoV.stl")