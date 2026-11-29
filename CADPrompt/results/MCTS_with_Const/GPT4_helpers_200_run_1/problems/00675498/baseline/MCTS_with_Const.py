import cadquery as cq
# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347
# Trapezoid dimensions
trap_height = 0.374227
trap_base_short = 0.280836
trap_base_long = 0.562673
extrude_depth = rect_width
# Start a workplane at the XY origin
wp = cq.Workplane("XY")
# Draw rectangle base; lower left corner at (0,0)
wp = wp.moveTo(0, 0).lineTo(rect_length, 0).lineTo(rect_length, rect_width).lineTo(0, rect_width).close()
# Attach trapezoid at the top (y = rect_width), aligning its longer base to the rectangle's top edge
# Left attach point for trapezoid (aligned flush to rectangle's left)
trap_left_x = 0
trap_left_y = rect_width
trap_right_x = trap_left_x + trap_base_long
trap_right_y = rect_width
# The shorter base will be above, parallel to longer base, shifted right so right sides align
shorter_top_left_x = trap_right_x - trap_base_short
shorter_top_left_y = rect_width + trap_height
shorter_top_right_x = trap_right_x
shorter_top_right_y = rect_width + trap_height
# Draw trapezoid as a wire, starting from left attach
wp = wp.moveTo(trap_left_x, trap_left_y)
wp = wp.lineTo(trap_right_x, trap_right_y)
wp = wp.lineTo(shorter_top_right_x, shorter_top_right_y)
wp = wp.lineTo(shorter_top_left_x, shorter_top_left_y)
wp = wp.close()
# Extrude the unified profile
result = wp.extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")