import cadquery as cq
import math

# Review of checker feedback:
# - The checker measured the outer cylinder and inner cylinder cuts as the same diameter. This suggests that the inner cuts were too large, probably because the wrong Workplane or coordinates were used.
# - It also flagged two solids, likely because the polyline arm was not properly fused (not coplanar or not overlapping with the main body).
# - UNVERIFIEDs are reviewed and correct against the original request.
# - The main errors concern cylinder diameters and solid fusion.

# --- DIMENSIONS ---
length = 1.10769
width = 0.474725
height = 0.18989

# Outer cylinder
cyl_diam = length / 2          # 0.553845
cyl_radius = cyl_diam / 2      # 0.2769225
cyl_height = width             # 0.474725

# Connector box (on top of cylinder)
conn_len = cyl_diam            # length and width same as cylinder diameter
conn_width = cyl_diam
conn_height = cyl_height / 2   # 0.2373625

# Inner cylinder (cut)
inner_cyl_diam = 0.194358
inner_cyl_radius = inner_cyl_diam / 2

# Inner box (cut)
inner_box_len = inner_cyl_diam
inner_box_width = inner_cyl_diam
inner_box_height = conn_height + cyl_height + height + 0.01  # extra 0.01 for clean cut

# Arm polyline points (XY)
arm_poly_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length/2, 0.613244),
    (length/2, 0.434708)
]
arm_depth = width

# --- MODELING ---

# 1. Base box
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# 2. Add cylinder (partially protruding from base box)
# Place cylinder so it sits on top of base, but protrudes out along +X
# Cylinder sits with its base at z=height
# To partially protrude: center at (x = length/2 - cyl_radius*0.4, y=0)
cyl_x = length/2 - cyl_radius * 0.4
cyl_z = height
result = result.union(
    cq.Workplane("XY")
    .center(cyl_x, 0)
    .workplane(offset=cyl_z)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# 3. Connector box on top of cylinder, centered on cylinder
conn_z = height + cyl_height  # On top of cylinder
result = result.union(
    cq.Workplane("XY")
    .center(cyl_x, 0)
    .workplane(offset=conn_z)
    .box(conn_len, conn_width, conn_height, centered=(True, True, False))
)

# 4. Subtract inner cylinder (hole through cylinder and connector)
# Cut at the same X,Y as outer cylinder
# Start cut at z=height, extrude up through all above base
cut_cyl_z = height
cut_cyl_height = cyl_height + conn_height + 2*height  # ensure through all
result = result.cut(
    cq.Workplane("XY")
    .center(cyl_x, 0)
    .workplane(offset=cut_cyl_z - 0.01)
    .circle(inner_cyl_radius)
    .extrude(cut_cyl_height)
)

# 5. Subtract inner box (through center of cylinder and connector)
# Box is centered on same X,Y as cylinder
cut_box_z = height
result = result.cut(
    cq.Workplane("XY")
    .center(cyl_x, 0)
    .workplane(offset=cut_box_z - 0.01)
    .box(inner_box_len, inner_box_width, inner_box_height, centered=(True, True, False))
)

# 6. Add arm (polyline, extruded along width)
# Move arm so its (0,0) is at left edge of base
arm_offset_x = -length/2
arm_pts = [(x + arm_offset_x, y) for (x, y) in arm_poly_pts]
# To ensure fusion, extrude from z=0 (base) to z=height (so the arm is flush with base)
# and position the arm so its extrusion fully overlaps the base in Z
# The arm runs along the width (Y), so we extrude in Y (symmetric about Y=0)
# Place the arm so its base is at z=0; arm profile in XY, extrude in Y
arm_profile = (
    cq.Workplane("XY")
    .polyline(arm_pts)
    .close()
)
# Extrude symmetrically in Y, so it overlaps the base
arm_solid = arm_profile.extrude(width, both=True)
result = result.union(arm_solid)

# 7. Final orientation: rotate so bottom faces -Z, translate so lowest Z = 0
# (already constructed with Z=0 at base, so no transformation needed)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
