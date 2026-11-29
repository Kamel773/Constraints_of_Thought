import cadquery as cq
import math

diameter = 0.955953
width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062
delta_offset = 0.698688
trapezium_height = diameter - delta_offset  # 0.257265

# Create base cylinder
result = cq.Workplane('XY').circle(diameter/2).extrude(width)

# Calculate Y positions for the trapezium
trapezium_y_base = diameter/2
trapezium_y_top = trapezium_y_base - trapezium_height

# Define points for the trapezium profile (on XY plane)
trapezium_pts = [
    (-trapezium_base/2, trapezium_y_base),
    (trapezium_base/2, trapezium_y_base),
    (trapezium_top/2, trapezium_y_top),
    (-trapezium_top/2, trapezium_y_top)
]

# Extrude the trapezium down through the cylinder for the cut
cut_depth = width + 1e-3

# Cut the trapezium from the cylinder
result = result.cut(
    cq.Workplane('XY')
      .polyline(trapezium_pts)
      .close()
      .extrude(cut_depth)
)

# Translate the result as specified
result = result.translate((0, width/2, -0.272116))

result.val().exportStl("MCTS_with_Const.stl")
