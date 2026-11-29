import cadquery as cq
# Step 1: Sketch base rectangle
result = cq.Workplane("XY").rect(1.125, 1.5)
# Step 2: Extrude to height
result = result.extrude(0.06)
# Step 3: Sketch slot on top face, centered
result = result.faces("+Z").workplane().rect(0.3825, 0.7575).cutBlind(-0.03)
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")