import cadquery as cq
# Create a rectangular block
result = cq.Workplane("XY").rect(0.47368, 0.31579).extrude(0.75)
# Position a cylinder above the midpoint of the rectangle and negatively extrude it through the block to create a circular hole
result = result.faces("+Z").workplane().center(0.23684, 0.157895).circle(0.098103).extrude(-0.75)
# Create a thin slit with a width of 0.007895 units extending from the top of the circular hole to the shorter edge of the rectangle
slit = cq.Workplane("XY").rect(0.007895, 0.31579).extrude(0.553868)
result = result.cut(slit.translate((0.23684 - 0.0039475, 0.157895 - 0.157895, 0.75 - 0.146132)))
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")