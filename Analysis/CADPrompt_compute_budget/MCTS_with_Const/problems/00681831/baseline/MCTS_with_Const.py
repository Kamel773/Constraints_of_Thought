import cadquery as cq
import math

diameter = 0.955953
radius = diameter / 2
width = 0.295686
offset = 0.698688
trap_base = 0.163062
trap_top = 0.163062
trap_height = diameter - offset

trap_center_y = radius
trap_half_base = trap_base / 2
trap_half_top = trap_top / 2

trap_pts = [
    (-trap_half_base, trap_center_y),
    (trap_half_base, trap_center_y),
    (trap_half_top, trap_center_y - trap_height),
    (-trap_half_top, trap_center_y - trap_height)
]

# Make circle as a wire (2D), extrude it
circle_solid = cq.Workplane("XY").circle(radius).extrude(width)
# Make trapezoid as a wire (2D), close it, extrude it
trap_wire = cq.Workplane("XY").polyline(trap_pts).close()
trap_solid = trap_wire.extrude(width)

result = circle_solid.cut(trap_solid)
result = result.translate((0, width / 2, -0.272116))
result.val().exportStl("MCTS_with_Const.stl")