from cadquery import cq

cylinder = (cq.Workplane("XY")
             .circle(0.75)
             .extrude(0.381001)
             .faces(">Z")
             .workplane(centerOption="CenterOfMass")
             .circle(0.030099)
             .cutThruAll())

cylinder.val().exportStl("CoT_RS.stl")