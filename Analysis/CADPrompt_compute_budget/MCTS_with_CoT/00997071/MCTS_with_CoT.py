import cadquery as cq
# Main rectangle dimensions
main_length = 0.636792
main_width = 0.56638
# Side rectangle dimensions
side_length = main_length + 0.113207*2  # 0.863206
side_width = 0.141509
# Extrusion height
thickness = 0.099057
# Circular hole diameter
hole_dia = 0.318396
# Start a 2D sketch
wp = cq.Workplane('XY')
# Draw main rectangle centered at origin
wp = wp.rect(main_length, main_width)
# Positions for side rectangles: they are centered on Y at +-(main_width/2), and extend horizontally
side_rect_y = (main_width/2)
# Add top side rectangle
wp = wp.rect(side_length, side_width).translate((0, side_rect_y, 0))
# Add bottom side rectangle
wp = wp.rect(side_length, side_width).translate((0, -side_rect_y, 0))
# Combine and extrude
solid = wp.combine().extrude(thickness)
# Cut central hole
result = solid.faces('>Z').workplane(centerOption='CenterOfBoundBox').hole(hole_dia)
result.val().exportStl("MCTS_with_CoT.stl")