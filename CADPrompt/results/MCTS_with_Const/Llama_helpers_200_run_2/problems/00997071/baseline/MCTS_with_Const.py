import cadquery as cq
result = (
    cq.Workplane("XY")
   .rect(0.636792, 0.56638)
   .extrude(0.099057)
   .faces(">Z").fillet(0.01)
   .union(
        cq.Workplane("XY")
       .rect(0.636792 + 0.113207*2, 0.141509)
       .translate([-0.636792/2 - 0.113207, 0, 0])
       .extrude(0.099057)
    )
   .union(
        cq.Workplane("XY")
       .rect(0.636792 + 0.113207*2, 0.141509)
       .translate([0.636792/2 + 0.113207, 0, 0])
       .extrude(0.099057)
    )
   .faces(">Z").hole(0.318396/2)
)
result.val().exportStl("MCTS_with_Const.stl")