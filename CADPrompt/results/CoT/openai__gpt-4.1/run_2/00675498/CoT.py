import cadquery as cq

# Dimensions
rect_length = 0.75
rect_width = 0.664347
trap_height = 0.374227
trap_base_short = 0.280836
trap_base_long = 0.562673
extrude_depth = 0.664347

# Rectangle corners (centered at origin)
rect_left = -rect_length / 2
rect_right = rect_length / 2
rect_bottom = -rect_width / 2
rect_top = rect_width / 2

# Trapezoid coordinates (Y+ side of rectangle)
trap_top_y = rect_top
trap_bottom_y = trap_top_y + trap_height
trap_left_x = -trap_base_long / 2
trap_right_x = trap_base_long / 2
trap_top_left_x = -trap_base_short / 2
trap_top_right_x = trap_base_short / 2

# Create the combined profile using a polyline loop
result = (
    cq.Workplane('XY')
    .moveTo(rect_left, rect_bottom)
    .lineTo(rect_right, rect_bottom)
    .lineTo(rect_right, rect_top)
    .lineTo(trap_right_x, trap_top_y)
    .lineTo(trap_top_right_x, trap_bottom_y)
    .lineTo(trap_top_left_x, trap_bottom_y)
    .lineTo(trap_left_x, trap_top_y)
    .lineTo(rect_left, rect_top)
    .close()
)

# Extrude the combined profile
solid = result.extrude(extrude_depth)

# Export to STL
solid.val().exportStl("CoT.stl")
