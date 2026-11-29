import cadquery as cq
import math

base_length = 1.40217
base_width = 0.062517
base_height = 0.75
mid_length = 1.27174
mid_width = 0.050517
mid_height = 0.75
trap_base = 1.33696
trap_angle_deg = 72
trap_height = 0.75

mid_top_z = base_height + mid_height
trap_angle_rad = math.radians(trap_angle_deg)
trap_top = trap_base - 2 * trap_height / math.tan(trap_angle_rad / 2)
trap_top = max(trap_top, trap_base - 0.2)
trap_thickness = mid_width + 0.01

base = cq.Workplane('XY').box(base_length, base_width, base_height, centered=(True, True, False))
mid = (
    cq.Workplane('XY')
    .workplane(offset=base_height)
    .box(mid_length, mid_width, mid_height, centered=(True, True, False))
)
trap_points = [
    (-trap_base / 2, -trap_height / 2),
    (trap_base / 2, -trap_height / 2),
    (trap_top / 2, trap_height / 2),
    (-trap_top / 2, trap_height / 2)
]
trap = (
    cq.Workplane('XY')
    .workplane(offset=mid_top_z)
    .polyline(trap_points)
    .close()
    .extrude(trap_thickness)
)
result = base.union(mid).union(trap)
result.val().exportStl('CoV.stl')