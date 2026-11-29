import cadquery as cq
import math
# Dimensions for the first rectangle (base)
length1 = 1.40217
width1 = 0.062517
height1 = 0.75
# Create base rectangle
base = cq.Workplane('XY').box(length1, width1, height1)
# Dimensions for the second rectangle (on top of the first)
length2 = 1.27174
width2 = 0.103421
height2 = 0.75
offset_z2 = height1 / 2 + height2 / 2
second_rect = cq.Workplane('XY').transformed(offset=(0,0,offset_z2)).box(length2, width2, height2)
model = base.union(second_rect)
# Trapezoid parameters (on top of the second rectangle)
trap_base = 1.33696     # base width (X direction)
trap_top = 1.28         # top width (X direction), slightly smaller than base
trap_height = 0.75      # height (Z direction)
trap_width = 0.12       # width (Y direction), slightly longer than width2
trap_angle_deg = 72     # angle at base (not directly used, but specified)
# Calculate trapezoid 2D profile points (centered at origin)
b = trap_base / 2
t = trap_top / 2
w = trap_width / 2
points = [
    (-b, -w),
    (b, -w),
    (t, w),
    (-t, w)
]
# Place trapezoid on top of second rectangle
offset_z3 = height1 + height2 + trap_height / 2
trapezoid = (
    cq.Workplane('XY')
    .transformed(offset=(0,0,offset_z3))
    .polyline(points)
    .close()
    .extrude(trap_height)
)
result = model.union(trapezoid)
result.val().exportStl("MCTS_with_Const.stl")
