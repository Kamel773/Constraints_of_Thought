from cadquery import cq

diameter = 0.374906
height = 0.1875

circle_center_x = diameter / 2
circle_center_y = diameter * 2 - 0.187124
circle_radius = diameter / 2

polygon_point1 = (0, 0)
polygon_point2 = (0, diameter)
polygon_point3 = ((diameter * 0.7) + 0.01883 - 0.0001, diameter)

# Create a circle centered at the specified location with the given radius
circle = cq.Workplane("XY").moveTo(circle_center_x, circle_center_y).circle(circle_radius)

circle = circle.extrude(height) # Convert the circle to a solid and extrude it

# Define the points of the custom polygon
polygon = cq.Workplane("XY").polyline([polygon_point1, polygon_point2, polygon_point3]).close()

polygon = polygon.extrude(height) # Convert the polygon to a solid and extrude it

# Combine the circle and polygon to form the heart shape
heart_shape = circle.union(polygon)

# Translate the heart shape to center it vertically
final_model = heart_shape.translate((0, -height/2, 0))

# Save the final model as an STL file
final_model.val().exportStl("Const.stl")