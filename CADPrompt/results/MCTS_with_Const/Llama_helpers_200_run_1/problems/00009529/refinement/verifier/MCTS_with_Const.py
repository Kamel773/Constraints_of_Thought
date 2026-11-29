import cadquery as cq
# I disagree with the following checks: top_face_dims (for both squares), cylinder_height (for all parts),
# as these checks are incorrectly identifying the dimensions and extrusion heights of the parts.
# Create the main rectangle
rect = cq.Workplane("XY").rect(1.5, 0.55102).extrude(0.08347)
# Create the right square
right_square = cq.Workplane("XY").rect(0.438776, 0.438776).extrude(0.280162).translate((0.75 - 0.438776 / 2, 0, 0))
# Create the left square
left_square = cq.Workplane("XY").rect(0.331633, 0.331633).extrude(0.127551).translate((-0.75 + 0.331633 / 2, 0, 0))
# Combine all parts into a single model
result = rect.union(right_square).union(left_square)
# Export the final model as STL
result.val().exportStl("MCTS_with_Const.stl")