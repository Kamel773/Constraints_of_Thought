import cadquery as cq
diameter = 0.374906
height = 0.1875
radius = diameter / 2
circle_center = (radius, diameter * 2 - 0.187124)
polygon_points = [
    (0, 0),
    (0, diameter),
    (diameter * 0.7 + 0.01883 - 0.0001, diameter)
]
wp = cq.Workplane('XY')
circle = wp.moveTo(*circle_center).circle(radius).close().consolidateWires().toPending()
polygon = cq.Workplane('XY').polyline(polygon_points).close().consolidateWires().toPending()
# Create solids separately, then use union
circlesolid = circle.extrude(height)
polygonsolid = polygon.extrude(height)
solid = circlesolid.union(polygonsolid)
solid = solid.translate((0, 0, -height / 2))
solid.val().exportStl("MCTS_with_CoT.stl")