import cadquery as cq
u_base_length = 0.75
u_width = 0.3
wall_thickness = 0.15
rect_extra_width = 0.45
rect_width = u_width + rect_extra_width
rect_height = wall_thickness
extrude_height = 0.45
pts = [
    (0, 0),
    (u_base_length, 0),
    (u_base_length, wall_thickness),
    (u_base_length - wall_thickness, wall_thickness),
    (u_base_length - wall_thickness, u_width - wall_thickness),
    (u_base_length, u_width - wall_thickness),
    (u_base_length, u_width),
    (0, u_width),
    (0, u_width - wall_thickness),
    (wall_thickness, u_width - wall_thickness),
    (wall_thickness, wall_thickness),
    (0, wall_thickness)
]
rect_x_center = u_base_length / 2
rect_y = u_width
rect_w = rect_width
rect_h = rect_height
rect_pts = [
    (rect_x_center - rect_w / 2, rect_y),
    (rect_x_center + rect_w / 2, rect_y),
    (rect_x_center + rect_w / 2, rect_y + rect_h),
    (rect_x_center - rect_w / 2, rect_y + rect_h),
    (rect_x_center - rect_w / 2, rect_y) # closing the rectangle explicitly
]
wp = cq.Workplane("XY")
wp = wp.polyline(pts).close()
wp = wp.moveTo(rect_pts[0][0], rect_pts[0][1]).polyline(rect_pts[1:]).close()
result = wp.extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")