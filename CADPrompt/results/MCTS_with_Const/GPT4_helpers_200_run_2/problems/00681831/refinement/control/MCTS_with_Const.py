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
# Draw main cylinder
result = cq.Workplane('XY').circle(diameter / 2).extrude(width)
# Calculate trapezium position (centered at top, flat edge aligned with outer diameter)
cylinder_radius = diameter / 2
yb = cylinder_radius - trapezium_height  # y of bottom edge (closer to center)
yt = cylinder_radius                     # y of top edge (outermost)
x_left = -trapezium_base / 2
x_right = trapezium_base / 2
trapezium_pts = [
    (x_left, yb),
    (x_right, yb),
    (x_right, yt),
    (x_left, yt)
]
# Cut the trapezium from the top face
tool = (
    cq.Workplane('XY')
    .workplane(offset=width)
    .polyline(trapezium_pts)
    .close()
    .extrude(-width*2)
)
result = result.cut(tool)
# Final translation
result = result.translate((0, translate_y, translate_z))
result.val().exportStl("MCTS_with_Const.stl")
