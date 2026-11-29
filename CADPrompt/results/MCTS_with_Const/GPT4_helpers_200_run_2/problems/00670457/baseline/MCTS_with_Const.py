import cadquery as cq

# Dimensions
rect_length = 0.051687  # short edge
rect_width = 0.120604   # long edge
extrude_height = 0.75
trap_base = rect_length  # base of trapezium
trap_top = 0.025        # arbitrary, smaller than base, to form an isosceles trapezium
trap_height = 0.030     # arbitrary height for the trapezium

# Start sketching on XY
wp = cq.Workplane("XY")

# Draw rectangle, origin at (0,0)
wp = wp.moveTo(0, 0)
wp = wp.lineTo(rect_length, 0)
wp = wp.lineTo(rect_length, rect_width)
wp = wp.lineTo(0, rect_width)
wp = wp.close()

# Draw isosceles trapezium attached to top (y = rect_width) edge
trap_y_base = rect_width
trap_y_top = rect_width + trap_height
trap_x_base_left = 0
trap_x_base_right = trap_base
trap_x_top_left = (trap_base - trap_top) / 2
trap_x_top_right = trap_x_top_left + trap_top

# Start at left base corner (0, rect_width)
wp = wp.moveTo(trap_x_base_left, trap_y_base)
wp = wp.lineTo(trap_x_base_right, trap_y_base)
wp = wp.lineTo(trap_x_top_right, trap_y_top)
wp = wp.lineTo(trap_x_top_left, trap_y_top)
wp = wp.close()

# Extrude
result = wp.extrude(extrude_height)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
