import cadquery as cq
# Create a 2D sketch of the L-shaped bracket with the specified dimensions.
result = (cq.Workplane("XY")
          .rect(0.75, 0.015)
          .extrude(0.3)
          .union(cq.Workplane("XY")
                 .rect(0.15, 0.015)
                 .translate((0.75-0.15, 0))
                 .extrude(0.015))
           )
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")