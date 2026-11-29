from cadquery import cq

d = 0.955953  # diameter
w = 0.295686 # width
base_length = 0.163062 # base length of trapezium
offset = 0.698688  # offset for calculating height of trapezium
height = (d - offset)  # height of trapezium

# Create a circle with the specified diameter
circle = cq.Workplane('XY').circle(d/2)

# Cut out a small isosceles trapezium from the top of the circle
trapezium = (cq.Workplane('XY')
              .rect(base_length, height, centered=False)
              .wedge(base_length, height, base_length, height, 0, height)  # Added height as the zmax argument
              )

# Subtract the trapezium from the circle to create the sketch
sketch = circle.cut(trapezium)

# Extrude the sketch to create the cylindrical object
cylinder = sketch.extrude(w)

# Translate the cylinder to center it appropriately
result = cylinder.translate((0, w/2, -0.272116))

# Save the result as an STL file
result.val().exportStl('CoT_RS.stl')