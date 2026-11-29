import cadquery as cq

# Dimensions
main_length = 0.636792
main_width = 0.56638
main_height = 0.099057
side_tab_length = main_length + 0.113207 * 2  # 0.863206
side_tab_width = 0.141509
hole_diameter = 0.318396

# Start a new workplane
wp = cq.Workplane('XY')

# Draw the main rectangle (centered at origin)
wp = wp.rect(main_length, main_width)

# Add left tab (centered on left long edge)
left_tab_center_x = -main_length / 2
left_tab_center_y = 0
wp = wp.rect(side_tab_length, side_tab_width, centered=(True, True)).translate((left_tab_center_x, left_tab_center_y))

# Add right tab (centered on right long edge)
right_tab_center_x = main_length / 2
right_tab_center_y = 0
wp = wp.rect(side_tab_length, side_tab_width, centered=(True, True)).translate((right_tab_center_x, right_tab_center_y))

# Combine all and extrude
profile = wp.combine() if hasattr(wp, 'combine') else wp
result = profile.extrude(main_height)

# Cut the circular hole through the center
result = result.faces('>Z').workplane(centerOption="CenterOfMass").hole(hole_diameter)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")