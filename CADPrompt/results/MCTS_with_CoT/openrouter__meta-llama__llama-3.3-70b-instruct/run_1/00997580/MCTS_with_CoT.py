import cadquery as cq
# Create a sketch of the larger rectangle and extrude it to form the base object
result = (cq.Workplane("XY")
          .rect(1.125, 1.5)
          .extrude(0.06))
# Create a sketch of the smaller rectangle on the top face of the base object and negatively extrude it to form the slot
result = (result
          .faces(">Z")
          .workplane()
          .rect(0.3825, 0.7575)
          .cutBlind(-0.03))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")