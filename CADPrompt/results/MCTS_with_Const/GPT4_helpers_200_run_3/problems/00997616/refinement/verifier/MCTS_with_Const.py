import cadquery as cq
rect_width = 1.30586
rect_height = 0.616516
tri_total_height = 1.25576
tri_height = tri_total_height - rect_height
corner_tri_base = 0.019678
corner_tri_height = 0.101205
extrude_height = 0.023051
# Define pentagonal profile points
p0 = (0, 0)
p1 = (rect_width, 0)
p2 = (rect_width, rect_height)
p3 = (rect_width/2, rect_height + tri_height)
p4 = (0, rect_height)
# Define bottom left corner cut triangle
lt0 = (0, 0)
lt1 = (corner_tri_base, 0)
lt2 = (0, corner_tri_height)
# Define bottom right corner cut triangle
rt0 = (rect_width, 0)
rt1 = (rect_width - corner_tri_base, 0)
rt2 = (rect_width, corner_tri_height)
# Create main pentagon face
main_profile = (
    cq.Workplane("XY")
    .polyline([p0, p1, p2, p3, p4])
    .close()
)
# Extrude pentagon
solid = main_profile.extrude(extrude_height)
# Create left cut triangle and cut
left_tri = (
    cq.Workplane("XY")
    .polyline([lt0, lt1, lt2])
    .close()
    .extrude(extrude_height)
)
solid = solid.cut(left_tri)
# Create right cut triangle and cut
right_tri = (
    cq.Workplane("XY")
    .polyline([rt0, rt1, rt2])
    .close()
    .extrude(extrude_height)
)
solid = solid.cut(right_tri)
result = solid
# Get bounding box center before rotation
bb = result.val().BoundingBox()
center_x = (bb.xmax + bb.xmin) / 2
center_y = (bb.ymax + bb.ymin) / 2
center_z = (bb.zmax + bb.zmin) / 2
# Rotate -90 deg about Z axis (CCW)
result = result.rotate((0,0,0), (0,0,1), -90)
# Get new center after rotation
bb2 = result.val().BoundingBox()
center_rx = (bb2.xmax + bb2.xmin) / 2
center_ry = (bb2.ymax + bb2.ymin) / 2
center_rz = (bb2.zmax + bb2.zmin) / 2
# Translate so center is at (0.605354, -0.75, 0)
result = result.translate((0.605354 - center_rx, -0.75 - center_ry, 0 - center_rz))
result.val().exportStl("MCTS_with_Const.stl")
