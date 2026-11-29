import cadquery as cq
import math
# All dimensions in units as specified
# 1. Base rectangle
length1 = 1.40217
width1 = 0.062517
height1 = 0.75
base = cq.Workplane('XY').box(length1, width1, height1)
# 2. Second rectangle on top (centered, slightly smaller in length, slightly wider in width)
length2 = 1.27174
width2 = 0.103421
height2 = 0.75
offset_z2 = height1/2 + height2/2
second_rect = cq.Workplane('XY').transformed(offset=(0,0,offset_z2)).box(length2, width2, height2)
# Union the base and second rectangle
model = base.union(second_rect)
# 3. Trapezoidal prism on top
trap_base = 1.33696        # bottom (at second rectangle top)
trap_top = 1.28            # slightly smaller than base
trap_prism_height = 0.75   # extrusion height (vertical thickness)
trap_width = 0.12          # width (y dir, slightly longer than width2)
# Trapezoid points in XY, centered, base at y = -trap_width/2, top at y = +trap_width/2
b = trap_base/2
t = trap_top/2
w = trap_width/2
trap_points = [(-b, -w), (b, -w), (t, w), (-t, w)]
offset_z3 = height1 + height2 + trap_prism_height/2
trap = (
    cq.Workplane('XY')
    .transformed(offset=(0,0,offset_z3))
    .polyline(trap_points)
    .close()
    .extrude(trap_prism_height, both=False)
)
# Union all parts
result = model.union(trap)
result.val().exportStl("MCTS_with_Const.stl")
