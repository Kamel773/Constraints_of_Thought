import cadquery as cq
result = cq.Workplane("XY").circle(0.15/2).extrude(0.0375)
result = result.faces("<Z").workplane().rect(0.691425, 93715).extrude(0.02625).translate([0, 0, -0.02625])
result = result.rotate([0,0,1], [0,0,0], 90)
result.val().exportStl("CoV.stl")