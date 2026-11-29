from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(0.037173, 0.015931)
       .extrude(0.759401)
       .faces("<Z")
       .wires()
       .toPending()
       .extrude(0.015931, combine=True)
       ).val().exportStl("ToT.stl")