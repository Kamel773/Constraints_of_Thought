import cadquery as cq
result = cq.Workplane("XY").cylinder(0.2351695,0.75)
result = result.faces("<Z").workplane().moveTo(0, -0.247881).cylinder(0.076271, 0.082627)
result = result.faces("<Z").workplane().moveTo(0, -0.247881).cylinder(0.0379905, 0.190678)
result = result.rotate(cq.Vector(0,1,0), 90)
result.val().exportStl("CoV.stl")