import cadquery as cq

# Parameters
rect_width = 1.30586
rect_height = 0.616516
triangle_height = 1.25576 - rect_height  # 0.639244
cut_tri_base = 0.019678
cut_tri_height = 0.101205
extrude_height = 0.023051

# Rectangle base points (bottom left at (0,0))
rect_bl = (0, 0)  # bottom-left
rect_br = (rect_width, 0)  # bottom-right
rect_tr = (rect_width, rect_height)  # top-right
rect_tl = (0, rect_height)  # top-left

# Top triangle apex point (centered above the rectangle)
triangle_apex = (rect_width/2, rect_height + triangle_height)

# Cut triangle at bottom-left
cut_bl_p0 = rect_bl  # (0, 0)
cut_bl_p1 = (cut_tri_base, 0)
cut_bl_p2 = (0, cut_tri_height)

# Cut triangle at bottom-right
cut_br_p0 = rect_br  # (rect_width, 0)
cut_br_p1 = (rect_width - cut_tri_base, 0)
cut_br_p2 = (rect_width, cut_tri_height)

# Build outer pentagon profile
points = [
    # Start at bottom-left, offset by cut triangle
    (cut_tri_base, 0),          # after cut
    (rect_width - cut_tri_base, 0),  # after right cut
    (rect_width, cut_tri_height),    # up right
    rect_tr,                         # top-right
    triangle_apex,                   # apex
    rect_tl,                         # top-left
    (0, cut_tri_height),             # up left
    (cut_tri_base, 0)                # close loop
]

# Make the wire
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_height)
)
# Rotate -90 degrees around Z
result = result.rotate((0,0,0), (0,0,1), -90)
# Calculate current centroid
bbox = result.val().BoundingBox()
current_cx = (bbox.xmin + bbox.xmax)/2
current_cy = (bbox.ymin + bbox.ymax)/2
current_cz = (bbox.zmin + bbox.zmax)/2
# Target center
target_cx, target_cy, target_cz = 0.605354, -0.75, 0
# Compute translation vector
trans_dx = target_cx - current_cx
trans_dy = target_cy - current_cy
trans_dz = target_cz - current_cz
result = result.translate((trans_dx, trans_dy, trans_dz))

# Export
result.val().exportStl("Const.stl")