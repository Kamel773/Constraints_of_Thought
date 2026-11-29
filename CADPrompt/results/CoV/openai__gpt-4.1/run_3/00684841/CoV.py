import cadquery as cq
import math

outer_radius = 0.18
inner_radius = 0.177
sector_angle = math.radians(40)
sweep_rect_w = 0.0075
sweep_rect_h = 0.750037
sweep_rect_center = (-0.00375, 0)

def sector_face(r):
    # Create a sector as a Face
    wp = cq.Workplane('XZ').center(0, 0)
    pt1 = (r * math.sin(0), r * math.cos(0))
    pt2 = (r * math.sin(sector_angle), r * math.cos(sector_angle))
    arc_mid = (r * math.sin(sector_angle/2), r * math.cos(sector_angle/2))
    face = (
        wp.moveTo(0, 0)
        .lineTo(pt1[0], pt1[1])
        .threePointArc(arc_mid, pt2)
        .lineTo(0, 0)
        .close()
    )
    # Only return the Face, not try to close twice
    return face.val()

# Create the path as an Edge, not a Workplane (needed by sweep)
from cadquery import Edge

path_edge = Edge.makeLine(
    cq.Vector(0, -sweep_rect_h/2, 0),
    cq.Vector(0, sweep_rect_h/2, 0)
)

# Outer and inner sectors (should be Faces/Objects, created by sector_face)
outer_sector = sector_face(outer_radius)
inner_sector = sector_face(inner_radius)

# Sweep (using Face.sweep method, since Face is the base object)
outer_solid = outer_sector.sweep(path_edge)
inner_solid = inner_sector.sweep(path_edge)

# Cut inner from outer to hollow sector
hollow_sector = outer_solid.cut(inner_solid)

# Trim width using an intersected box to get 0.0075 width
box = (
    cq.Workplane('XY')
    .center(sweep_rect_center[0], sweep_rect_center[1])
    .box(sweep_rect_w, sweep_rect_h, 2*outer_radius, centered=(True, True, True))
    .val()
)
final_obj = hollow_sector.intersect(box)

# Position and rotate
final_obj = final_obj.translate((0.180047, -0.375015, 0)).rotate((0,0,0), (0,0,1), 180)

# Export to STL
final_obj.val().exportStl('CoV.stl')