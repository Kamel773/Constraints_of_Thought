import cadquery as cq
# Dimensions
main_length = 0.636792
main_width = 0.56638
side_rect_length = 0.636792 + 0.113207 * 2  # 0.863206
side_rect_width = 0.141509
thickness = 0.099057
hole_diameter = 0.318396
# Start main sketch
wp = cq.Workplane('XY')
# Draw main rectangle (centered at origin)
main = wp.rect(main_length, main_width)
# Draw side rectangles, centered on longer edges (left and right)
# Calculate Y positions for both side rectangles (they extend along X, placed at +/-Y)
side_y = (main_width / 2)
# Add left-side rectangle
main = main.rect(side_rect_length, side_rect_width).center(0, side_y)
# Add right-side rectangle
main = main.rect(side_rect_length, side_rect_width).center(0, -2*side_y)
# Reset to origin
main = main.center(0, side_y)
# Extrude
result = main.extrude(thickness)
# Cut circular hole at center (origin)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter)
# Export
result.val().exportStl("MCTS_with_Const.stl")