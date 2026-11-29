import cadquery as cq
result = cq.Workplane().cylinder(0.470339/2, 0.75).faces('<Z').workplane().center(-0.2351695, 0).cylinder(0.152542/2, 0.082627).faces('<Z').workplane().center(-0.2351695, 0).cylinder(75981/2, 0.190678)
result = result.rotate(cq.Vector(0,1,0), 90)
result.val().exportStl('CTP.stl')