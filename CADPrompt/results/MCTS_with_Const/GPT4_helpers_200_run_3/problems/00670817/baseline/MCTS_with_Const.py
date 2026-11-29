import cadquery as cq
# Step 1: Draw a circle with a diameter of 1.5 units on the XY plane as the base sketch for the cylinder.
result = cq.Workplane('XY').circle(1.5 / 2).extrude(0.113636)
# Step 2: Cut a hole with a diameter of 0.738636 units through the center axis of the cylinder, extending fully through its height.
result = result.faces('>Z').workplane().hole(0.738636, 0.113636)
result.val().exportStl("MCTS_with_Const.stl")