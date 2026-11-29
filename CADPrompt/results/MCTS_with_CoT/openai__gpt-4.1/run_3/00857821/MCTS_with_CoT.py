import cadquery as cq
diameter = 0.374906
height = 0.1875
circle_center = (diameter/2, diameter*2 - 0.187124)
circle_radius = diameter/2
polygon_pts = [
    (0, 0),
    (0, diameter),
    ((diameter*0.7)+0.01883-0.0001, diameter)
]
wp = cq.Workplane("XY")
circle = wp.moveTo(*circle_center).circle(circle_radius)
polygon = wp.polyline(polygon_pts).close()
union_2d = circle.union(polygon)
heart_3d = union_2d.extrude(height)
bbox = heart_3d.val().BoundingBox()
center_z = (bbox.zmax + bbox.zmin) / 2
heart_3d = heart_3d.translate((0, 0, -center_z))
heart_3d.val().exportStl("MCTS_with_CoT.stl")