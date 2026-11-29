import cadquery as cq
result = cq.Workplane('XY').cylinder(0.470339/2, 0.75)
padding = 0.247881
result = result.faces('>Z').workplane().center(0,-0.470339/2 + padding).cylinder(0.152542/2, 0.082627)
result = result.faces('>Z').workplane().center(0,-0.470339/2 + padding).cylinder(75981/2, 0.190678)
result = result.rotate((0,1,0), (0,0,0), -90)
result.val().exportStl('CoV.stl')