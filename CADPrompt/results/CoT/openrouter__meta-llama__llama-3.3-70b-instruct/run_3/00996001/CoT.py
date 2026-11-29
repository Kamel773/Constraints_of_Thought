from cadquery import cq

table = (cq.Workplane("XY")
           .rect(0.083333, 0.083333)
           .extrude(0.475)
           .faces("<Z")
           .rect(0.416667, 0.083333)
           .extrude(0.475)
           .faces("<Z")
           .rect(0.083333, 0.083333)
           .extrude(0.475)
           .faces(">Z")
           .hole(0.06875))
table.val().exportStl("CoT.stl")