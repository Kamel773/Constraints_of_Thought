import cadquery as cq
import math
# Parameters
diameter = 0.955953
width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062
offset = 0.698688
trapezium_height = diameter - offset
translate_y = width / 2
translate_z = -0.272116
# Main cylinder
cylinder = cq.Workplane('XY').circle(diameter / 2).extrude(width)
# Trapezium position (centered at top of cylinder, flat edge aligned with outer diameter)
cylinder_radius = diameter / 2
yb = cylinder_radius - trapezium_height  # y of bottom of trapezium (closer to center)
yt = cylinder_radius                     # y of top of trapezium (at outer edge)
x_left = -trapezium_base / 2
x_right = trapezium_base / 2
# Trapezium points (drawn on X-Y at Z=width)
trapezium_pts = [
    (x_left, yb),  # Lower left
    (x_right, yb), # Lower right
    (x_right, yt), # Upper right
    (x_left, yt),  # Upper left
]
# Extrude the trapezium as a cutting tool DOWN through the cylinder
trapezium_tool = (
    cq.Workplane('XY')
    .workplane(offset=width)
    .polyline(trapezium_pts)
    .close()
    .extrude(-width*2)
)
# Cut the tool from the cylinder
result = cylinder.cut(trapezium_tool)
# Translate as specified
result = result.translate((0, translate_y, translate_z))
# Export STL
result.val().exportStl("MCTS_with_Const.stl")
