import cadquery as cq

# Parameters
base_length = 0.75  # U-shaped base length (X direction)
base_width = 0.3    # U-shaped base width (Y direction)
wall_thickness = 0.15  # U arms thickness
closed_rect_extra = 0.45  # Amount by which the closing rectangle is wider than the U
extrude_height = 0.45  # Total height to extrude

# Calculate positions
# The U base starts at (0, 0), arms go up in +Y
total_width = base_width + closed_rect_extra  # Full width at closed end
rect_x_center = 0.0  # Centered on X
rect_y_pos = base_length  # Placed at the top of U
rect_x_min = -total_width/2
rect_x_max = total_width/2

# U shape outer rectangle
u_outer = [(-base_width/2, 0), (base_width/2, 0), (base_width/2, base_length), (-base_width/2, base_length)]
# Rectangle to close the U (wider than the U itself)
rect_outer = [(-total_width/2, base_length), (total_width/2, base_length), (total_width/2, base_length + wall_thickness), (-total_width/2, base_length + wall_thickness)]

# Build sketch
sk = (
    cq.Workplane("XY")
    .polyline(u_outer).close()
    .polyline(rect_outer).close()
)

# Extrude the entire profile
result = sk.extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")