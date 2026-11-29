from cadquery import cq

diameter = 0.374906
height = 0.1875

circle_center = (diameter/2, diameter*2 - 0.187124)
circle_radius = diameter/2

circle = cq.Workplane("XY").moveTo(circle_center[0], circle_center[1]).circle(circle_radius)

circle = circle.extrude(height)

polygon_points = [(0,0), (0,diameter), ((diameter*.7) + 0.01883 - 0.0001, diameter)]
polygon = cq.Workplane("XY").polyline(polygon_points).close()
polygon = polygon.extrude(height)

heart_shape = circle.union(polygon)
final_model = heart_shape.translate((0, 0, -height/2))

final_model.val().exportStl("Const.stl")