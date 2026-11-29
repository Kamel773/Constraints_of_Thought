import cadquery as cq; 
result = (cq.Workplane("XY")
   .rect(0.0625, 0.75).extrude(0.0034)
   .union(cq.Workplane("XZ")
       .rect(0.0625, 0.75).extrude(0.0034)
    )
); result.val().exportStl("MCTS_with_Const.stl")