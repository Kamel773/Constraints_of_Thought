import cadquery as cq
import math

# Parameters
base_length = 1.19143
triangle_height = 0.85714
fillet_r = 0.094286
fillet_outer_r = 0.107302
corner_hole_d = 0.094286
extrude_height = 0.085714
top_flat_y = 0.85714
rect_cut_width = 0.25
rect_cut_height = 0.09
rect_cut_offset = 0.015
base_cyl_hole_d = 0.12
base_cyl_hole_offset = 0.11
rotation_angle = 0
trans_x = 0
trans_y = 0
trans_z = 0

# Geometry points
def fillet_center(pt, angle):
    return (
        pt[0] + fillet_r * math.cos(angle),
        pt[1] + fillet_r * math.sin(angle)
    )

bl = (-base_length/2, 0)
br = (base_length/2, 0)
apex = (0, triangle_height)

left_theta = math.atan2(triangle_height, base_length/2)
right_theta = math.pi - left_theta

left_f = fillet_center(bl, left_theta)
right_f = fillet_center(br, right_theta)

top_flat_x0 = -(base_length/2 - (base_length/2)*(top_flat_y/triangle_height))
top_flat_x1 = (base_length/2 - (base_length/2)*(top_flat_y/triangle_height))
top_mid = ((top_flat_x0+top_flat_x1)/2, top_flat_y)
hole_offset = corner_hole_d/2 + 0.01
top_hole = (0, top_flat_y - rect_cut_offset - hole_offset)

# The problem: radiusArc requires previous entity, but moveTo does not create an edge.
# Instead, use threePointArc or first a lineTo, then radiusArc, or use lines and fillet.
# Solution: Draw polygon, then fillet the two bottom corners.
sk = (
    cq.Workplane('XY')
    .moveTo(bl[0], bl[1])
    .lineTo(top_flat_x0, top_flat_y)
    .lineTo(top_flat_x1, top_flat_y)
    .lineTo(br[0], br[1])
    .close()
    .fillet(fillet_r)
)

# Add corner holes (after extrusion, on main solid!)
solid = sk.extrude(extrude_height)

def add_corner_holes(sld):
    # Get the top face
    wp = sld.faces('>Z').workplane()
    # Find the actual filleted corner vertices for holes
    # For simplicity, use the calculated fillet centers
    # left corner
    sld = sld.faces('>Z').workplane().center(left_f[0], left_f[1]).hole(corner_hole_d)
    # right corner
    sld = sld.faces('>Z').workplane().center(right_f[0], right_f[1]).hole(corner_hole_d)
    # top
    sld = sld.faces('>Z').workplane().center(top_hole[0], top_hole[1]).hole(corner_hole_d)
    return sld

solid = add_corner_holes(solid)

# Rectangular cut
solid = (
    solid
    .faces('>Z').workplane()
    .center(0, -rect_cut_offset - rect_cut_height / 2)
    .rect(rect_cut_width, rect_cut_height, centered=True)
    .cutBlind(-extrude_height)
)

# Cylindrical hole through base
solid = (
    solid
    .faces('>Z').workplane(offset=-extrude_height/2)
    .center(0, base_cyl_hole_offset)
    .hole(base_cyl_hole_d, extrude_height + 0.01)
)

# Rotate and translate
result = (
    solid.rotate((0, 0, 0), (0, 0, 1), rotation_angle)
          .translate((trans_x, trans_y, trans_z))
)

# Export STL
result.val().exportStl('CTP.stl')