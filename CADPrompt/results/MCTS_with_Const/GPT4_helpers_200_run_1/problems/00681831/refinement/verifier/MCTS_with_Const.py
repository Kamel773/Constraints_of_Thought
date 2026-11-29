import cadquery as cq
import math

# Parameters
diameter = 0.955953
width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062  # equal to base
delta_offset = 0.698688
trapezium_height = diameter - delta_offset  # 0.257265

# Cylinder base
cyl = cq.Workplane('XY').circle(diameter/2).extrude(width)

# Trapezium position:
# The base of the trapezium sits at Y = diameter/2 (top edge of circle)
# The top of the trapezium is at Y = diameter/2 - trapezium_height
# The trapezium is centered at X=0
# The trapezium must cut THROUGH the circle, so we extrude cut through the entire width

trapezium_y_base = diameter/2
trapezium_y_top = trapezium_y_base - trapezium_height

# Define points for the isosceles trapezium, counter-clockwise
trapezium_pts = [
    (-trapezium_base/2, trapezium_y_base),
    (trapezium_base/2, trapezium_y_base),
    (trapezium_top/2, trapezium_y_top),
    (-trapezium_top/2, trapezium_y_top)
]

# The cut should go from bottom (Z=0) to top (Z=width)
trapezium_cut = (
    cq.Workplane('XY')
    .polyline(trapezium_pts)
    .close()
    .extrude(width + 1e-3)  # ensure cut through
)

# Cut the trapezium from the cylinder
result = cyl.cut(trapezium_cut)

# Translate as specified: (0, width/2, -0.272116)
result = result.translate((0, width/2, -0.272116))

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
