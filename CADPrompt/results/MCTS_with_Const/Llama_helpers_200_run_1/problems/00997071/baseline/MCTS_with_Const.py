import cadquery as cq
result = (
    cq.Workplane("XY")
    .rect(0.636792, 0.56638)
    .fillet(0.01)
    .add(cq.Workplane("XY")
         .rect(0.636792 + 0.113207*2, 0.141509)
         .translate((0, 0.21269)))
    .add(cq.Workplane("XY")
         .rect(0.636792 + 0.113207*2, 0.141509)
         .translate((0, -0.21269)))
).union().extrude(0.099057).faces(">Z").hole(0.318396/2)
result.val().exportStl("MCTS_with_Const.stl")