from cadquery import cq

d = 0.955953  # diameter
w = 0.295686  # width
base_length = 0.163062  # base length of the trapezium
offset = 0.698688  # offset for calculating the height of the trapezium
height = (d - offset)  # height of the trapezium

# Draw a circle with the specified diameter
circle = cq.Workplane('XY').circle(d/2).extrude(w)
# Cut out a small isosceles trapezium from the top of the circle
trapezium = (cq.Workplane('XY')
              .rect(base_length, height, centered=True)
              .translate((0, (d/2)-(height/2), 0))
              ).extrude(w)
# Subtract the trapezium from the circle
result = circle.cut(trapezium)
# Adjust the position of the cylinder by translating it
final_result = result.translate((0, w/2, -0.272116))
# Save the result as an STL file
final_result.val().exportStl('CoT.stl')