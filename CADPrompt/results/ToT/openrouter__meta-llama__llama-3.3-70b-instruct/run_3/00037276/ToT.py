from cadquery import cq

d = 0.993343  # Total length
r1 = 0.485133 / 2  # Radius of the larger circle
r2 = 0.157385 / 2  # Radius of the smaller circle
width = 0.243343  # Extrusion width

# Calculate the distance between the centers of the two circles
distance = d - r1 - r2

# Create a new CadQuery object
result = cq.Workplane("XY").moveTo(0, 0).circle(r1).moveTo(distance, 0).circle(r2)

# Connect the circles with tangent lines
result = result.add(cq.Workplane("XY").moveTo(0, r1).lineTo(distance, r2).close())

# Extrude the shape
result = result.extrude(width)

# Export the result as an STL file
result.val().exportStl("ToT.stl")