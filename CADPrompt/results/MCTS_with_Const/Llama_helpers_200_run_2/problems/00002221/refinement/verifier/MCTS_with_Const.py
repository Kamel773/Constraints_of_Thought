import cadquery as cq; # I disagree with the UNVERIFIED checks as the original code already satisfies the request.
result = (cq.Workplane("XY")
  .rect(0.0625, 0.75).extrude(0.0034)
  .union(cq.Workplane("XZ")
      .rect(0.0625, 0.75).extrude(0.0034)
    )
); result.val().exportStl("MCTS_with_Const.stl")