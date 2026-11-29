import cadquery as cq
# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347
# Trapezoid dimensions
trap_base_long = 0.562673
trap_base_short = 0.280836
trap_height = 0.374227
# Extrusion depth
extrude_depth = 0.664347
# Create rectangle profile (placed at origin)
wp = cq.Workplane("XY")
# Draw rectangle centered at origin
wp = wp.moveTo(-rect_length/2, -rect_width/2).rect(rect_length, rect_width, forConstruction=False)
# Attach trapezoid to one end (positive X side)
# The longer base of the trapezoid aligns with the rectangle's end (x = +rect_length/2)
# Position the trapezoid so its longer base is flush with the rectangle's end, vertically centered
trap_base_y0 = -trap_base_long/2
trap_base_y1 = trap_base_long/2
trap_top_y0 = -trap_base_short/2
trap_top_y1 = trap_base_short/2
trap_x0 = rect_length/2    # rectangle right end
trap_x1 = rect_length/2 + trap_height  # trapezoid top
# Draw the trapezoid
wp = wp.moveTo(trap_x0, trap_base_y0)
wp = wp.lineTo(trap_x0, trap_base_y1)
wp = wp.lineTo(trap_x1, trap_top_y1)
wp = wp.lineTo(trap_x1, trap_top_y0)
wp = wp.close()
# Extrude the combined profile
result = wp.extrude(extrude_depth)
result.val().exportStl("MCTS_with_CoT.stl")