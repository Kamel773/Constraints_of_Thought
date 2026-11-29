import cadquery as cq

diameter = 0.374906
height = 0.1875
circle_center_x = diameter / 2
circle_center_y = diameter * 2 - 0.187124
circle_radius = diameter / 2
poly_pts = [(0, 0), (0, diameter), (diameter * 0.7 + 0.01883 - 0.0001, diameter)]

# Create and extrude the circle
circle = (
    cq.Workplane('XY')
    .moveTo(circle_center_x, circle_center_y)
    .circle(circle_radius)
    .extrude(height)
)

# Create and extrude the polygon
polygon = (
    cq.Workplane('XY')
    .polyline(poly_pts)
    .close()
    .extrude(height)
)

# Union the two solids and translate
result = circle.union(polygon).translate((0, 0, -height / 2))

result.val().exportStl('CTP.stl')