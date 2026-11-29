import cadquery as cq
square_size = 0.86802
extrude_height = 0.152284
semi_diameter = square_size
semi_radius = semi_diameter / 2
# Draw the square
wp = cq.Workplane('XY').rect(square_size, square_size)
# Draw the semi-circle attached to the top edge of the square
# The center of the top edge of the square is at (0, square_size/2)
semi_center_y = square_size / 2
wp = wp.moveTo(0, semi_center_y).radiusArc((semi_radius, semi_center_y), semi_radius)
wp = wp.threePointArc((0, semi_center_y + semi_radius), (-semi_radius, semi_center_y))
wp = wp.close()
result = wp.extrude(extrude_height)
result.val().exportStl("MCTS_with_CoT.stl")