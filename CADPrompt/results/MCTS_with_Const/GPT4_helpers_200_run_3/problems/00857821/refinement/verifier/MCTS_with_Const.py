import cadquery as cq
diameter = 0.374906
height = 0.1875
circle_center = (diameter/2, diameter*2 - 0.187124)
circle_radius = diameter/2
poly_p0 = (0, 0)
poly_p1 = (0, diameter)
poly_p2 = ((diameter * 0.7) + 0.01883 - 0.0001, diameter)
polygon = cq.Workplane("XY").polyline([poly_p0, poly_p1, poly_p2]).close().consolidateWires().extrude(height)
circle = cq.Workplane("XY").moveTo(*circle_center).circle(circle_radius).extrude(height)
combined = polygon.union(circle)
result = combined.translate((0, 0, -height/2))
result.val().exportStl("MCTS_with_Const.stl")