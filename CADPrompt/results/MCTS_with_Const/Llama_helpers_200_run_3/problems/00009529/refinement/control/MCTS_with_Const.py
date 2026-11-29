import cadquery as cq
# Create the base rectangle
base_rectangle = cq.Workplane("XY").rect(1.5, 0.55102).extrude(0.08347)
# Create the right square
right_square = cq.Workplane("XY").rect(0.438776, 0.438776).extrude(0.280162).translate((0.75 - 0.438776 / 2, -0.27551, 0))
# Create the left square
left_square = cq.Workplane("XY").rect(0.331633, 0.331633).extrude(0.127551).translate((-0.75 + 0.331633 / 2, -0.27551, 0))
# Combine the shapes
result = base_rectangle.union(right_square).union(left_square)
# Export the result as an STL file
result.val().exportStl("MCTS_with_Const.stl")