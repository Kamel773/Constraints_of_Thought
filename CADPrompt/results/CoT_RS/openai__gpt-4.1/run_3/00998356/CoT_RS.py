import cadquery as cq
import math

# Parameters
base_length = 1.19143
height = 0.85714
extrude_height = 0.085714
corner_round_inner_radius = 0.094286
corner_round_outer_diameter = 0.214604
hole_diameter = 0.094286

# Triangle vertices (isosceles, base on X axis, center at X=0)
A = (-base_length / 2, 0)
B = (base_length / 2, 0)
C = (0, height)

# Flat top: chop off the top vertex - define a line below C, parallel to base
flat_top_y = height  # Flat edge at the same height as top
flat_offset = 0.05   # Amount below the top vertex (adjust as needed)
flat_top_y -= flat_offset

# At height flat_top_y, the triangle's width is w = base_length * (1 - (height - flat_top_y)/height)
flat_w = base_length * (1 - (height - flat_top_y) / height)
flat_left = (-flat_w / 2, flat_top_y)
flat_right = (flat_w / 2, flat_top_y)

# 2D sketch: triangle with top cut off
triangle_pts = [A, B, flat_right, flat_left]

# Start sketch and make face
# FIX: Just use .polyline + .close() + .consolidateWires() + .makeFace(), do NOT call workplane() or wire() on an already-closed wire
tri_wire = cq.Workplane("XY").polyline(triangle_pts).close().consolidateWires()
if hasattr(tri_wire, "makeFace"):
    tri_face = tri_wire.makeFace()
else:
    tri_face = tri_wire.toPending().makeFace()  # fallback for old versions
tri = cq.Workplane("XY").add(tri_face)

# Extrude to create solid first (so fillet can work)
tri_solid = tri.extrude(extrude_height)

# Now fillet the vertical edges of the solid (that begin at the base corners)
fillet_radius = (corner_round_outer_diameter - 2 * corner_round_inner_radius) / 2 + corner_round_inner_radius

# Fillet only the two vertical edges at A & B
# Select edges at base (z=0), parallel to Z
tri_solid = tri_solid.edges("<Z and (|(X==%f and Y==%f)| |(X==%f and Y==%f)|)" % (A[0], A[1], B[0], B[1])).fillet(fillet_radius)

# Create holes near corners (offset inwards by 0.16 units from vertices for clearance)
hole_offset = 0.16

# Locations for holes
hole_locs = [
    (A[0] + hole_offset * math.cos(math.atan2(flat_left[1]-A[1], flat_left[0]-A[0])),
     A[1] + hole_offset * math.sin(math.atan2(flat_left[1]-A[1], flat_left[0]-A[0]))) ,
    (B[0] + hole_offset * math.cos(math.atan2(flat_right[1]-B[1], flat_right[0]-B[0])),
     B[1] + hole_offset * math.sin(math.atan2(flat_right[1]-B[1], flat_right[0]-B[0]))),
    ((flat_left[0]+flat_right[0])/2, flat_top_y - hole_offset)
]

for loc in hole_locs:
    tri_solid = tri_solid.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([loc]).hole(hole_diameter)

# Cut rectangular section from top flat edge
rect_cut_width = flat_w * 0.4
rect_cut_height = 0.13
rect_cut = (
    cq.Workplane("XY")
      .center(0, flat_top_y - rect_cut_height/2)
      .rect(rect_cut_width, rect_cut_height)
      .extrude(extrude_height * 2)
)
tri_solid = tri_solid.cut(rect_cut)

# Cut cylindrical hole near base center
base_center_x = 0
base_center_y = 0 + 0.16  # 0.16 upward from base
cyl_hole = (
    cq.Workplane("XY")
      .center(base_center_x, base_center_y)
      .circle(hole_diameter/2)
      .extrude(extrude_height * 2)
)
tri_solid = tri_solid.cut(cyl_hole)

# Final orientation/translation if needed
# For example, rotate 180 deg about X to put base on XY, and translate to Z=0
tri_solid = tri_solid.rotate((0,0,0), (1,0,0), 180).translate((0,0,extrude_height/2))

# Export
tri_solid.val().exportStl("CoT_RS.stl")
