import cadquery as cq

diameter = 0.374906
height = 0.1875

circle_cx = diameter / 2
circle_cy = diameter * 2 - 0.187124
circle_r = diameter / 2

poly_p0 = (0, 0)
poly_p1 = (0, diameter)
poly_p2 = ((diameter * 0.7) + 0.01883 - 0.0001, diameter)

poly_wire = cq.Workplane("XY").polyline([poly_p0, poly_p1, poly_p2, poly_p0]).close().wire()
circle_wire = cq.Workplane("XY").moveTo(circle_cx, circle_cy).circle(circle_r).wire()

poly_wire_obj = poly_wire.val()
circle_wire_obj = circle_wire.val()

combined_face = cq.Face.makeFromWires(poly_wire_obj, [circle_wire_obj])

result = cq.Workplane("XY").add(combined_face).extrude(height)

result = result.translate((0, 0, -height/2))

result.val().exportStl("MCTS_with_Const.stl")