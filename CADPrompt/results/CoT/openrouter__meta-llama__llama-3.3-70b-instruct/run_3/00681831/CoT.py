from cadquery import cq

d = 0.955953  # diameter
w = 0.295686  # width
offset = 0.698688  # offset
t = 0.163062  # base and top length of trapezium
h = d - offset  # height of trapezium

# Create a circle with the specified diameter
circle = cq.Workplane("XY").circle(d/2).extrude(1)
# Cut out a small isosceles trapezium from the top of the circle
trapezium = (cq.Workplane("XY")
              .rect(t, h, centered=True)
              .translate((0, (d - t) / 2, 0))
              .extrude(1))
# Subtract the trapezium from the circle to create the sketch
sketch = circle.cut(trapezium)
# Extrude the sketch to create the cylindrical object
cylinder = sketch
# Adjust the position of the cylinder
cylinder = cylinder.translate((0, w/2, -0.272116))
# Save the output as an STL file
cylinder.val().exportStl("CoT.stl")