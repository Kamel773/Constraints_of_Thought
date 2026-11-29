import cadquery as cq
main_length = 1.1056
main_width = 1.22951
rect_length = 1.76342
rect_width = 0.368852
rect_height = 2 * rect_width
extrude_depth = 0.122951
half_main_length = main_length / 2
half_main_width = main_width / 2
half_rect_length = rect_length / 2
half_rect_width = rect_width / 2
half_rect_height = rect_height / 2
# Create the top profile as a single closed wire
wp = cq.Workplane('XY')
# Start at top-left of main square
start_x = -half_main_length
start_y = half_main_width
# Points for the profile
pts = []
# Left rectangle (protrusion)
pts.append((start_x, start_y))
pts.append((start_x - half_rect_width, half_rect_length))
pts.append((start_x - half_rect_width, -half_rect_length))
pts.append((start_x, -half_main_width))
# Bottom edge of main square
pts.append((half_main_length, -half_main_width))
# Right rectangle (protrusion)
pts.append((half_main_length + half_rect_width, -half_rect_length))
pts.append((half_main_length + half_rect_width, half_rect_length))
pts.append((half_main_length, half_main_width))
# Close the profile
pts.append((start_x, start_y))
# Build the wire and extrude
profile = wp.polyline(pts).close().extrude(extrude_depth)
result = profile
result.val().exportStl("MCTS_with_Const.stl")
