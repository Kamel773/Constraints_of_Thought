import cadquery as cq

# Parameters
diameter = 0.374906
height = 0.1875

# Circle parameters
circle_center_x = diameter / 2
circle_center_y = diameter * 2 - 0.187124
circle_radius = diameter / 2

# Polygon points
poly_pt0 = (0, 0)
poly_pt1 = (0, diameter)
poly_pt2 = ((diameter * 0.7) + 0.01883 - 0.0001, diameter)
polygon_points = [poly_pt0, poly_pt1, poly_pt2]

# Make the 2D heart base by combining circle and polygon
circle = (
    cq.Workplane('XY')
    .center(circle_center_x, circle_center_y)
    .circle(circle_radius)
)
polygon = (
    cq.Workplane('XY')
    .polyline(polygon_points).close()
)

# Convert wires to faces (no need for .close() on a circle, and avoid chaining .close for wires)
circle_face = circle.faces().val()
polygon_face = polygon.faces().val()

# Union the two faces (make a compound)
heart_2d = cq.Workplane('XY').add(circle_face).add(polygon_face).combine()

# Extrude the 2D shape into 3D
heart_3d = heart_2d.extrude(height)

# Center the object vertically along Z
heart_3d = heart_3d.translate((0, 0, -height/2))

# Export to STL
heart_3d.val().exportStl('CoT_RS.stl')
