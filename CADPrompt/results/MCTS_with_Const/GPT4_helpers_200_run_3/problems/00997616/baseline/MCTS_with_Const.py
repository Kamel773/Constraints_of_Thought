import cadquery as cq
rect_width = 1.30586
rect_height = 0.616516
tri_total_height = 1.25576
tri_height = tri_total_height - rect_height
corner_tri_base = 0.019678
corner_tri_height = 0.101205
extrude_height = 0.023051
p0 = (0, 0)
p1 = (rect_width, 0)
p2 = (rect_width, rect_height)
p3 = (rect_width/2, rect_height + tri_height)
p4 = (0, rect_height)
lt0 = (0, 0)
lt1 = (corner_tri_base, 0)
lt2 = (0, corner_tri_height)
rt0 = (rect_width, 0)
rt1 = (rect_width - corner_tri_base, 0)
rt2 = (rect_width, corner_tri_height)
main_profile = (
    cq.Workplane("XY")
    .polyline([p0, p1, p2, p3, p4])
    .close()
)
main_face = main_profile
left_tri = (
    cq.Workplane("XY")
    .polyline([lt0, lt1, lt2])
    .close()
    .extrude(extrude_height)
)
right_tri = (
    cq.Workplane("XY")
    .polyline([rt0, rt1, rt2])
    .close()
    .extrude(extrude_height)
)
solid = main_face.extrude(extrude_height)
solid = solid.cut(left_tri)
solid = solid.cut(right_tri)
result = solid
bb = result.val().BoundingBox()
center_x = (bb.xmax + bb.xmin) / 2
center_y = (bb.ymax + bb.ymin) / 2
center_z = (bb.zmax + bb.zmin) / 2
result = result.rotate((0,0,0), (0,0,1), -90)
bb2 = result.val().BoundingBox()
center_rx = (bb2.xmax + bb2.xmin) / 2
center_ry = (bb2.ymax + bb2.ymin) / 2
center_rz = (bb2.zmax + bb2.zmin) / 2
result = result.translate((0.605354 - center_rx, -0.75 - center_ry, 0 - center_rz))
result.val().exportStl("MCTS_with_Const.stl")