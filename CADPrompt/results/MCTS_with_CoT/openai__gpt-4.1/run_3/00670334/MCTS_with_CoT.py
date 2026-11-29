import cadquery as cq

# Step 1: Create a rectangle sketch with length 0.75 and width 0.4 units
result = cq.Workplane('XY').rect(0.75, 0.4).extrude(0.2375)

# Step 2: Add a circular hole with diameter 0.11875 at the center of the top face
result = result.faces('>Z').workplane().hole(0.11875)

# Export the final solid as STL
result.val().exportStl("MCTS_with_CoT.stl")