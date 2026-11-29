import cadquery as cq
# Step 1: Create base rectangle 0.75 x 0.5 on XY
result = cq.Workplane('XY').rect(0.75, 0.5).extrude(0.75)
# Step 2: On top face, create rectangle 0.25 x 0.5, centered along width
cutout = (
    result.faces('>Z')
    .workplane()
    .center(0, 0)
    .rect(0.25, 0.5)
    .cutBlind(-0.25)
)
cutout.val().exportStl("MCTS_with_CoT.stl")