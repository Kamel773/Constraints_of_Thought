from cadquery import cq

diameter = 0.955953
trapezium_base_length = 0.163062
trapezium_top_length = 0.163062
trapezium_height = diameter - 0.698688
width = 0.295686
translation_x = 0
translation_y = width / 2
translation_z = -0.272116

# Create a circle with the specified diameter for the cylindrical object's base
result = cq.Workplane("XY").circle(diameter / 2).extrude(width)

# Define the dimensions of the small isosceles trapezium to be cut out
trapezium = cq.Workplane("XY").rect(trapezium_base_length, trapezium_height).extrude(width)

# Cut out the small isosceles trapezium from the top of the circle
result = result.cut(trapezium.translate((0, diameter / 2 - trapezium_height / 2, 0)))

# Adjust the position of the cylinder to center it appropriately
result = result.translate((translation_x, translation_y, translation_z))

# Save the result as an STL file
result.val().exportStl("Const.stl")