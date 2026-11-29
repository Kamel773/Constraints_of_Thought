import cadquery as cq
import math
outer_radius = 0.18
sector_angle_deg = 60
sector_angle_rad = math.radians(sector_angle_deg)
rect_width = 0.0075
rect_length = 0.750037
rect_center_x = -0.00375
rect_center_y = 0
inner_offset = 0.002
inner_radius = outer_radius - inner_offset
def sector_points(radius):
    angle1 = math.radians(-sector_angle_deg/2)
    angle2 = math.radians(sector_angle_deg/2)
    p0 = (radius * math.cos(angle1), radius * math.sin(angle1))
    p1 = (radius * math.cos(angle2), radius * math.sin(angle2))
    return [(0, 0), p0, p1]
def make_sector_wire(radius):
    pts = sector_points(radius)
    wp = cq.Workplane("XZ")
    # Make sector as lines and arc (not a closed wire directly)
    wire = (
        wp.moveTo(*pts[0])
          .lineTo(*pts[1])
          .threePointArc(pts[0], pts[2])
          .lineTo(*pts[0])
    )
    return wire

def make_path_rect(length, width, center_x, center_y):
    x0 = center_x - width/2
    x1 = center_x + width/2
    y0 = center_y - length/2
    y1 = center_y + length/2
    return [
        (x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)
    ]
rect_pts = make_path_rect(rect_length, rect_width, rect_center_x, rect_center_y)
rect_path = cq.Workplane("XY").polyline(rect_pts).close()
# Outer and inner sectors as faces
outer_sector_profile = make_sector_wire(outer_radius)
inner_sector_profile = make_sector_wire(inner_radius)
# Need to create Faces from Wires, then cut out inner from outer
outer_face = outer_sector_profile.close().wires().toPending().faces().val()
inner_face = inner_sector_profile.close().wires().toPending().faces().val()
# Subtract the inner face from the outer face to get the ring segment face
ring_sector_face = cq.Face.makeFace(outer_face.wire())
ring_sector_face = ring_sector_face.cut(inner_face)
solid = cq.Workplane("XZ").add(ring_sector_face)
# Sweep along rect_path
swept = solid.sweep(rect_path, multisection=False, isFrenet=True)
# Transform as in original
final = swept.translate((0.180047, -0.375015, 0)).rotate((0,0,0), (0,0,1), 180)
final.val().exportStl("MCTS_with_CoT.stl")