import cadquery as cq
diameter = 0.374906
height = 0.1875
circle_center_x = diameter / 2
circle_center_y = diameter * 2 - 0.187124
circle_radius = diameter / 2
circle = cq.Workplane("XY").moveTo(circle_center_x, circle_center_y).circle(circle_radius).close().consolidateWires().toPending()
circle_2d = circle 
top_right_x = (diameter * 0.7) + 0.01883 - 0.0001
polygon_points = [
    (0, 0),
    (0, diameter),
    (top_right_x, diameter)
]
polygon = cq.Workplane("XY").polyline(polygon_points).close().consolidateWires().toPending()
polygon_2d = polygon
circle_solid = circle_2d.offset2D(0.0, kind='intersection').extrude(0.01).faces('>Z').wires().toPending()
polygon_solid = polygon_2d.offset2D(0.0, kind='intersection').extrude(0.01).faces('>Z').wires().toPending()
# Create planar solids from the wires, then project back to 2D
circle_face = cq.Workplane("XY").add(circle_2d.wires().val()).close().consolidateWires().toPending().extrude(0.01)
polygon_face = cq.Workplane("XY").add(polygon_2d.wires().val()).close().consolidateWires().toPending().extrude(0.01)
# Union their faces (solids)
heart_2d_solid = circle_face.union(polygon_face)
# Now get the outer wire of the unioned solid, and build the 3D body
heart_outline = heart_2d_solid.faces('>Z').wires().toPending()
heart_3d = cq.Workplane("XY").add(heart_outline.val()).close().consolidateWires().toPending().extrude(height)
heart_3d = heart_3d.translate((0, 0, -height / 2))
heart_3d.val().exportStl("MCTS_with_CoT.stl")