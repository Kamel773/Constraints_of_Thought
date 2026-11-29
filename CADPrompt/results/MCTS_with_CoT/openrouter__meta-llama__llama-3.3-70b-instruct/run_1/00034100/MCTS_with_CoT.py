import cadquery as cq
# Step 1: Create a rectangular block
result = cq.Workplane('XY').rect(0.47368, 0.31579).extrude(0.75)
# Step 2: Position a cylinder above the midpoint of the rectangle and negatively extrude it
result = result.faces('>Z').workplane().center(0.23684, 0.157895).cylinder(0.098103, 0.75)
# Step 3: Create a thin slit extending from the top of the circular hole to the shorter edge of the rectangle
result = result.faces('>Z').workplane(-0.146132).center(-0.23684 + 0.007895/2, 0.157895).rect(0.007895, 0.196132).cutThruAll()
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")