import cadquery as cq
# Step 1: Create rectangle sketch and extrude to form the prism
result = cq.Workplane("XY").rect(1, 0.75).extrude(0.75)
# Step 2: Create circle at the center of the top face
result = result.faces("+Z").workplane().circle(0.25).cutThruAll()
# Export the final object
result.val().exportStl("MCTS_with_CoT.stl")