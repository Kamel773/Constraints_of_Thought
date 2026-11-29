from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.03906).extrude(0.75)
              .faces(">Z")
              .circle(0.02337).cutThruAll())

cylinder = cylinder.translate((0, 0, 0.375))

cylinder.val().exportStl("CoT.stl")