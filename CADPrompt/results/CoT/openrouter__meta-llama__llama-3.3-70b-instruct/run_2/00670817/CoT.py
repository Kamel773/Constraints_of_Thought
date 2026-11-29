from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.75)
              .extrude(0.113636)
              .faces("<Z")
              .workplane(centerOption="CenterOfMass")
              .circle(0.369318)
              .cutThruAll())

cylinder.val().exportStl("CoT.stl")