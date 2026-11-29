import cadquery as cq
# Create a U-shaped sketch on the X-Y plane with dimensions 0.75 units in length and 0.199115 units in width.
U_shape = (cq.Workplane("XY").rect(0.75, 0.199115).extrude(0.165929) - cq.Workplane("XY").rect(0.75 - 2*0.05, 0.199115).extrude(0.165929))
# Create two square sketches positioned at the bottom left and bottom right corners of the U-shaped object with dimensions of 0.126106 units by 0.225664 units.
left_square = cq.Workplane("XY").rect(0.126106, 0.225664).extrude(0.165929).translate((0, -0.199115/2))
right_square = cq.Workplane("XY").rect(0.126106, 0.225664).extrude(0.165929).translate((0.75 - 0.126106, -0.199115/2))
# Combine the U-shaped solid with the square features
result = U_shape.union(left_square).union(right_square)
result.val().exportStl("MCTS_with_CoT.stl")