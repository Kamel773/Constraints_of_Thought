
from cadquery import cq

# Create a circle with a diameter of 0.95 units
circle = cq.Workplane('XY').circle(0.475)

# Extrude the circle to form a cylinder with a height of 0.475 units
cylinder = circle.extrude(0.475)

# Create a rectangle with a width of 0.76 units and a length of 0.7 units
rectangle = cq.Workplane('XY').rect(0.76, 0.7)

# Center the rectangle on the top surface of the cylinder
centered_rectangle = rectangle.center(0.475, 0.475)

# Extrude the rectangle vertically to a height of 0.0275 units
extruded_rectangle = centered_rectangle.extrude(0.0275)

# Cut out the cylinder to make space for the extruded rectangle
result = cylinder.faces('<Z').workplane().rect(0.76, 0.7).cutBlind(-0.0275)

# Extrude the rectangle to about half the height of the cylinder (0.2375 units)
final_result = result.union(extruded_rectangle.faces('<Z').workplane().rect(0.76, 0.7).extrude(0.2375 - 0.0275))

# Save the output as an STL file
final_result.val().exportStl('CoT.stl')
