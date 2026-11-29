import cadquery as cq
import math
outer_radius = 0.18
thickness = 0.003
inner_radius = outer_radius - thickness
sector_angle = 40
def make_sector(wp, radius, angle_deg):
    a0 = -angle_deg / 2
    a1 = angle_deg / 2
    p0 = (radius * math.cos(math.radians(a0)), radius * math.sin(math.radians(a0)))
    p1 = (radius * math.cos(math.radians(a1)), radius * math.sin(math.radians(a1)))
    return (
        wp.moveTo(0,0)
        .lineTo(p0[0], p0[1])
        .radiusArc(p1, radius)
        .lineTo(0,0)
        .close()
        .consolidateWires()
        .close() # ensure sketch is closed
        .toPending()
        .close()
    )
# Create the outer sector face and extrude
outer_sector = make_sector(cq.Workplane("XY"), outer_radius, sector_angle)
outer_sector_face = outer_sector.close().consolidateWires().close().toPending().close().wire().toPending().close().face()
outer_solid = outer_sector_face.extrude(0.750037)
# Create the inner sector face and extrude
inner_sector = make_sector(cq.Workplane("XY"), inner_radius, sector_angle)
inner_sector_face = inner_sector.close().consolidateWires().close().toPending().close().wire().toPending().close().face()
inner_solid = inner_sector_face.extrude(0.750037)
# Subtract inner solid from outer solid to get the sector ring
sector_ring = outer_solid.cut(inner_solid)
# Position as in original script
result = sector_ring.translate((0.180047, -0.375015, 0)).rotate((0,0,0), (0,0,1), 180)
result.val().exportStl("MCTS_with_Const.stl")
