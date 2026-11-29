from cadquery import cq

tag = (cq.Workplane("XY")
       .rect(18869, 0.870954)
       .fillet(0.217746)
       .edges(">|Z")
       .fillet(0.217746)
       .extrude(0.108869)
       .faces(">Z")
       .workplane(centerOption="CenterOfMass")
       .circle(0.195965/ 2)
       .extrude(-0.108869, combine=False)
       .translate((0.228625, 0, 0.108869 / 2))
       ).val().exportStl("CoT.stl")