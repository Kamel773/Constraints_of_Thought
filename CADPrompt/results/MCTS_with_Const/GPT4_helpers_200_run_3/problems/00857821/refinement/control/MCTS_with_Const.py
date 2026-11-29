import cadquery as cq

diameter = 0.374906
height = 0.1875

circle_center = (diameter/2, diameter*2 - 0.187124)
circle_radius = diameter/2

poly_p0 = (0, 0)
poly_p1 = (0, diameter)
poly_p2 = ((diameter * 0.7) + 0.01883 - 0.0001, diameter)
poly_p3 = (diameter, 0)

polygon = cq.Workplane("XY").polyline([poly_p0, poly_p1, poly_p2, poly_p3]).close()
circle = cq.Workplane("XY").moveTo(*circle_center).circle(circle_radius)

polygon_wire = polygon.ctx.pendingWires[0]
circle_wire = circle.ctx.pendingWires[0]

face = cq.Workplane("XY").add(cq.Face.makeFromWires(polygon_wire, [circle_wire]))
solid = face.extrude(height)
bb = solid.val().BoundingBox()
center_x = (bb.xmin + bb.xmax)/2
center_y = (bb.ymin + bb.ymax)/2
solid = solid.translate((-center_x, -center_y, -height/2))

result = solid
result.val().exportStl("MCTS_with_Const.stl")