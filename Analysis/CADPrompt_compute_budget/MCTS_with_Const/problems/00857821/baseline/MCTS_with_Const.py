import cadquery as cq
diameter = 0.374906
height = 0.1875
circle_center = (diameter / 2, diameter * 2 - 0.187124)
circle_radius = diameter / 2
poly_pt1 = (0, 0)
poly_pt2 = (0, diameter)
poly_pt3 = ((diameter * 0.7) + 0.01883 - 0.0001, diameter)
circle_wire = cq.Workplane("XY").moveTo(*circle_center).circle(circle_radius)
circle_face = circle_wire.consolidateWires().faces().first()
polygon_wire = cq.Workplane("XY").polyline([poly_pt1, poly_pt2, poly_pt3, poly_pt1])
polygon_face = polygon_wire.consolidateWires().faces().first()
heart_2d = circle_face.union(polygon_face)
heart_3d = heart_2d.extrude(height)
result = heart_3d.translate((0, 0, -height/2))
result.val().exportStl("MCTS_with_Const.stl")