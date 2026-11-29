from cadquery import cq

tag = (cq.Workplane("XY")
           .rect(0.75, 0.75)
           .edges("<Y")
           .fillet(0.375)
           .extrude(0.16071)
           .faces(">Z")  # Change '<Z' to '>Z'
           .workplane(centerOption="CenterOfMass")
           .circle(0.1339285).cutThruAll())

tag.val().exportStl("CoT_RS.stl")