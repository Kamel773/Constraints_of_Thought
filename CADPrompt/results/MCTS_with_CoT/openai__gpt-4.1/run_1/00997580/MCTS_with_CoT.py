import cadquery as cq
# Step 1: Sketch base rectangle on XY plane
base = cq.Workplane("XY").rect(1.125, 1.5)
# Step 2: Extrude base to height 0.06
base = base.extrude(0.06)
# Step 3: Sketch slot rectangle on top face, centered
slot = base.faces("+Z").workplane().rect(0.3825, 0.7575).cutBlind(-0.03)
# Export the final solid
slot.val().exportStl("MCTS_with_CoT.stl")