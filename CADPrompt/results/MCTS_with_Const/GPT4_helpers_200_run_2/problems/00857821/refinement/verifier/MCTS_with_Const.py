import cadquery as cq

diameter = 0.374906
height = 0.1875
circle_radius = diameter / 2
circle_center_x = diameter / 2
circle_center_y = diameter * 2 - 0.187124
poly_pt1 = (0, 0)
poly_pt2 = (0, diameter)
poly_pt3 = (diameter * 0.7 + 0.01883 - 0.0001, diameter)

# Build polygon face
polygon = (
    cq.Workplane('XY')
    .polyline([poly_pt1, poly_pt2, poly_pt3])
    .close()
)

# Build circle face
circle = (
    cq.Workplane('XY')
    .center(circle_center_x, circle_center_y)
    .circle(circle_radius)
)

# Union the two faces as a single 2D object before extrusion
combined = polygon.union(circle)
solid = combined.extrude(height)
result = solid.translate((0, 0, -height/2))
result.val().exportStl("MCTS_with_Const.stl")