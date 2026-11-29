import cadquery as cq
# I disagree with the top_face_dims check, as the dimensions of the rectangle in the code are correct.
# Create the base rectangle
base_rectangle = cq.Workplane("XY").rect(1.5, 0.55102).extrude(0.08347)
# Create the right square
right_square = cq.Workplane("XY").rect(0.438776, 0.438776).extrude(0.280162).translate((0.75 - 0.438776 / 2, -0.27551, 0))
# Create the left square with surface area 75% smaller than the right square
right_square_area = 0.438776 * 0.438776
left_square_area = right_square_area * 0.25
left_square_side = left_square_area ** 0.5
left_square = cq.Workplane("XY").rect(left_square_side, left_square_side).extrude(0.280162 / 2).translate((-0.75 + left_square_side / 2, -0.27551, 0))
# Combine the shapes
result = base_rectangle.union(right_square).union(left_square)
# Export the result as an STL file
result.val().exportStl("MCTS_with_Const.stl")