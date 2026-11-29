import cadquery as cq
# Step 1: Create the base rectangle (0.75 x 0.5)
result = cq.Workplane('XY').rect(0.75, 0.5).extrude(0.75)
# Step 2: On the top face, sketch the cutout rectangle (0.25 x 0.5), centered horizontally, aligned with the top edge
# The center of the rectangle relative to the block center is (0, (0.5/2)-(0.5/2)) = (0, 0.25)
cutout_center_y = (0.5/2) - (0.5/2)  # Since cutout is full width, aligns with top edge
result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(0, 0.25).rect(0.25, 0.5).cutBlind(-0.25)
result.val().exportStl("MCTS_with_CoT.stl")