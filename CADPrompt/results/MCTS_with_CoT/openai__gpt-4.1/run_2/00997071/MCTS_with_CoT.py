import cadquery as cq
# Dimensions
main_length = 0.636792
main_width = 0.56638
extrude_height = 0.099057
side_rect_length = 0.636792 + 0.113207*2  # 0.863206
side_rect_width = 0.141509
hole_dia = 0.318396
# Start sketching the main rectangle
wp = cq.Workplane('XY')
# Draw the main rectangle centered at origin
wp = wp.rect(main_length, main_width)
# Draw left side rectangle (centered on left edge)
wp = wp.rect(side_rect_length, side_rect_width, centered=True).moveTo(0, main_width/2 - side_rect_width/2)
# Draw right side rectangle (centered on right edge)
wp = wp.rect(side_rect_length, side_rect_width, centered=True).moveTo(0, -(main_width/2 - side_rect_width/2))
# Combine all sketches into one profile
profile = (cq.Workplane('XY')
    .rect(main_length, main_width)
    .pushPoints([(0, main_width/2 - side_rect_width/2), (0, -(main_width/2 - side_rect_width/2))])
    .rect(side_rect_length, side_rect_width)
)
# Extrude the profile
solid = profile.extrude(extrude_height)
# Cut the center hole
final = solid.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_dia)
final.val().exportStl("MCTS_with_CoT.stl")