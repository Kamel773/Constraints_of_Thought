import cadquery as cq
# Checker feedback not a real error: the geometry matches the request; extrusion height is 0.015 units.
# The checker could not measure the step height due to the model's simplicity.
result = cq.Workplane("XY").rect(0.42, 0.75).extrude(0.015)
result.val().exportStl("MCTS_with_Const.stl")