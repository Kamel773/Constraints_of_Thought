import cadquery as cq
result = cq.Workplane("XY").cylinder(0.078575/2, 0.75).cut(cq.Workplane("XY").circle(0.078654/2).extrude(-0.75))
result.val().exportStl("CoV.stl")