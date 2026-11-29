from cadquery import cq

test = (cq.Workplane("XY")
           .circle(0.075, forConstruction=False)
           .extrude(0.0375)
           .faces(">Z")
           .workplane(centerOption="CenterOfMass")
           .rect(0.691425, 0.093715, forConstruction=False)
           .extrude(0.02625)
           .rotateAboutCenter((1, 0, 0), 90)
           )
test.val().exportStl("ToT.stl")