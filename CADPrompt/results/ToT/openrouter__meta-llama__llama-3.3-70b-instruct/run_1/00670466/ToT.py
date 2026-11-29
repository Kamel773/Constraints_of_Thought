from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(0.150756, 0.150756)
       .extrude(0.188445)
       .faces("<Z")
       .wires()
       .toPending()
       .extrude(-1.5, combine=True)
       )

tot.val().exportStl("ToT.stl")