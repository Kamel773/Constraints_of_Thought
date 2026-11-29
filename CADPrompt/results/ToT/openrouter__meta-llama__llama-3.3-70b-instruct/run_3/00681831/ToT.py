from cadquery import cq

cq = cq
# Define the diameter and width of the cylinder
D = 0.955953
W = 0.295686
# Define the base length of the trapezium
B = 0.163062
# Define the offset for calculating the height of the trapezium
O = 0.698688
# Calculate the height of the trapezium
H = (D - O)
# Create a new CadQuery object
result = (cq.Workplane("XY")
           # Draw a circle with the specified diameter
           .circle(D/2)
           # Cut out a small isosceles trapezium from the top of the circle
           .polygon(4, B/2, False)
           .translate((0, -H/2, 0))
           # Extrude the sketch to create the cylindrical object
           .extrude(W)
           # Adjust the position of the cylinder
           .translate((0, W/2, -0.272116)))
# Save the output as an STL file
result.val().exportStl("ToT.stl")