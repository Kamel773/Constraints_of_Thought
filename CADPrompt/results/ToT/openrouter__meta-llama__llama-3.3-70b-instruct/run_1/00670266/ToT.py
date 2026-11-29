from cadquery import cq

tag = (cq.Workplane("XY")
       .rect(1.08869, 0.870954)
       .fillet(0.217746, "_>Z and >X and <Y")
       .extrude(0.108869)
       .faces(">Z")
       .workplane(centerOption="CenterOfMass")
       .move(0.228625, 0)
       .circle(0.195965 / 2)
       .cutThruAll())

tag.val().exportStl("ToT.stl")