from cadquery import cq

tag = (cq.Workplane("XY")
           .rect(0.75, 0.75)
           .edges("<Y")
           .fillet(0.375)
           .wires()
           .toPending()
           .extrude(0.16071)
           .faces("<Z")
           .hole(0.133929, 0.16071))

tag.val().exportStl("CoT.stl")