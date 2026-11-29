import cadquery as cq
import math

sector_angle = 40
outer_radius = 0.18
inner_radius = 0.179
path_len = 0.750037
path_offset_x = -0.00375

def make_sector_wedge(wp, r, angle):
    a_rad = math.radians(angle)
    x1 = r * math.sin(0)
    z1 = r * math.cos(0)
    x2 = r * math.sin(a_rad)
    z2 = r * math.cos(a_rad)
    # Only moveTo at the beginning; do NOT return to (0,0) before close(), as that causes a degenerate arc
    s = (
        wp.moveTo(x1, z1)
        .threePointArc(((x1 + x2) / 2, (z1 + z2) / 2), (x2, z2))
        .lineTo(0,0)
        .close()
    )
    return s

path = (
    cq.Workplane('XY').center(path_offset_x, 0)
      .moveTo(0, path_len / 2)
      .lineTo(0, -path_len / 2)
      .lineTo(0.001, -path_len / 2)  # tiny nonzero value to close; ensures non-degenerate face
      .close()
      .edges('|Y').val()
)

outer_sector = make_sector_wedge(cq.Workplane('XZ'), outer_radius, sector_angle)
outer_solid = outer_sector.sweep(path)
inner_sector = make_sector_wedge(cq.Workplane('XZ'), inner_radius, sector_angle)
inner_solid = inner_sector.sweep(path)

result = (
    outer_solid.cut(inner_solid)
    .translate((0.180047, -0.375015, 0))
    .rotate((0, 0, 0), (0, 0, 1), 180)
)

result.val().exportStl('CoV.stl')