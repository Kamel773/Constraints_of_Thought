from cadquery import cq

# Define the points of the parallelogram
points = [(0.6147, 0), (1.500795, 0), (0.886095, 0.354438), (0, 0.354438)]

# Create a CadQuery workplane
workplane = cq.Workplane("XY")

# Draw the parallelogram and extrude it to a height of 0.425326 units
obj = workplane.polyline(points).close().extrude(0.425326)

# Define the dimensions of the square
square_size_x = 0.306589
square_size_y = 0.25874

# Calculate the center of the parallelogram
center_x = (points[0][0] + points[2][0]) /2
center_y = (points[0][1] + points[2][1]) / 2

# Draw the square inside the parallelogram and negatively extrude it to create a hole
obj = obj.faces('>Z').workplane().moveTo(center_x - square_size_x / 2, center_y - square_size_y / 2).rect(square_size_x, square_size_y).cutThruAll()

# Save the object as an STL file
obj.val().exportStl("CoT_RS.stl")