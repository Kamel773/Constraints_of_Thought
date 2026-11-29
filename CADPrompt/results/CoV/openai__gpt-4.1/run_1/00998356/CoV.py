import cadquery as cq

base_length = 1.19143
height = 0.85714
tri_thickness = 0.085714
base_y = 0
top_y = height
round_outer_r = 0.107302
hole_r = 0.094286 / 2
hole_d = 0.094286
flat_y = top_y - 0.05

# Step 1: Triangle with rounded base corners
p0 = (-base_length / 2 + round_outer_r, base_y)
p1 = (base_length / 2 - round_outer_r, base_y)
p2 = (0, flat_y)
base_left_center = (-base_length / 2, base_y + round_outer_r)
base_right_center = (base_length / 2, base_y + round_outer_r)

# build profile as wire
w = (
    cq.Workplane('XY')
    .moveTo(*p0)
    .radiusArc(base_left_center, round_outer_r)
    .lineTo(*p1)
    .radiusArc(base_right_center, round_outer_r)
    .lineTo(*p2)
    .close()
)

# Step 2: Face
profile = w
face = profile.workplane().close().consolidateWires().faces().first()

# Step 3: Holes at corners
hole_pts = [base_left_center, base_right_center, (0, flat_y)]
for hx, hy in hole_pts:
    face = face.workplane(centerOption='CenterOfMass').center(hx, hy).hole(hole_d)

# Step 4: Extrude
solid = face.extrude(tri_thickness)

# Step 5: Cut rectangle from top edge
rect_w = 0.35
rect_h = 0.09
rect_y = flat_y - rect_h / 2
solid = solid.cut(
    cq.Workplane('XY').center(0, rect_y).rect(rect_w, rect_h).extrude(tri_thickness * 2)
)

# Step 6: Cylindrical hole at center of base
base_cyl_x = 0
base_cyl_y = base_y + round_outer_r
solid = solid.faces('>Z').workplane().center(base_cyl_x, base_cyl_y).hole(hole_d)

# Step 7: Output
solid.val().exportStl('CoV.stl')