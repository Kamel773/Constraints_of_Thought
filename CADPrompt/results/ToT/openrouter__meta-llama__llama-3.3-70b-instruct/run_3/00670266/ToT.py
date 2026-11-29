from cadquery import cq

tag = (cq.Workplane("XY")
           .rect(1.08869, 0.870954)
           .fillet(0.217746)
           .extrude(0.108869)
           .faces(">Z")
           .workplane(centerOption="CenterOfMass")
           .circle(0.195965 / 2)
           .cutThruAll()
           .translate((0.228625 - 1.08869 / 2, 0, 0.108869 / 2))
           )
tag.val().exportStl("ToT.stl")