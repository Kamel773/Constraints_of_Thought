import cadquery as cq
import math

# Parameters
diameter = 0.955953
width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062  # equal to base
delta_offset = 0.698688
trapezium_height = diameter - delta_offset  # 0.257265

# Create base cylinder
result = cq.Workplane('XY').circle(diameter/2).extrude(width)

# Calculate trapezium position - remove from 'top' of cylinder (positive Y direction)
# Place trapezium so its base is tangent to the top edge of the circle, centered at Y=diameter/2
# The base of the trapezium is at Y = diameter/2
# The top of the trapezium is at Y = diameter/2 - trapezium_height
# The trapezium is centered on X=0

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
cut_depth = width + 1e-3  # slightly more than width to ensure cut through

# Cut the trapezium from the cylinder
result = result.cut(
    cq.Workplane('XY')
      .polyline(trapezium_pts)
      .close()
      .extrude(cut_depth)
)

# Translate the result as specified
result = result.translate((0, width/2, -0.272116))

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
