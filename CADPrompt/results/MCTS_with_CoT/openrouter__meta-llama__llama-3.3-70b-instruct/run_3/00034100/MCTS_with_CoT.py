import cadquery as cq
# Create a rectangular block with dimensions 0.47368 units in length, 0.31579 units in width, and 0.75 units in height.
result = cq.Workplane('XY').rect(0.47368, 0.31579).extrude(0.75)
# Position a cylinder with a diameter of 0.196206 units above the midpoint of the rectangle and negatively extrude it through the block to create a circular hole.
cylinder = cq.Workplane('XY').moveTo(0.47368/2, 0.31579/2).circle(0.196206/2).extrude(-0.75)
result = result.cut(cylinder)
# Create a thin slit with a width of 0.007895 units extending from the top of the circular hole to the shorter edge of the rectangle.
slit = cq.Workplane('XY').moveTo(0.47368/2, 0.31579/2 + 0.196206/2 + 0.007895/2).rect(0.007895, 0.196132).extrude(-0.196132)
result = result.cut(slit)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")