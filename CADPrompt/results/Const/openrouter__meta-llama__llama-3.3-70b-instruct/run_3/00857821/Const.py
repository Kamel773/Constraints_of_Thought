from cadquery import cq

diameter = 0.374906
height = 0.1875

circle_center_x = diameter / 2
circle_center_y = diameter * 2 - 0.187124
circle_radius = diameter / 2

polygon_point1 = (0, 0)
polygon_point2 = (0, diameter)
polygon_point3 = ((diameter * 0.7) + 0.01883 - 0.0001, diameter)

# Create a circle centered at (diameter/2, diameter*2 - 0.187124) with a radius of (diameter/2)
circle = cq.Workplane('XY').moveTo(circle_center_x, circle_center_y).circle(circle_radius)

circle = circle.consolidate()

# Define the points of the custom polygon
polygon = cq.Workplane('XY').polyline([polygon_point1, polygon_point2, polygon_point3]).close()

polygon = polygon.consOLIDate()

# Combine the circle and the custom polygon to form the heart shape
heart_shape = circle.union(polygon)

# Extrude the heart shape to create a 3D object
extruded_heart = heart_shape.extrude(height)

# Translate the extruded heart shape to center it vertically
final_model = extruded_heart.translate((0, -height/2, 0))

# Save the output as an STL file
final_model.val().exportStl("Const.stl")