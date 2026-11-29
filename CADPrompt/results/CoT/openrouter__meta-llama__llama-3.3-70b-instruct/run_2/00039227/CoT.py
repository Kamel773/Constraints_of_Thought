from cadquery import cq

# Create a cylinder
radius = 1.27949 / 2
height = 1
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Create a rectangle
width = 0.787604
length = 0.506095
rectangle = cq.Workplane("XY").rect(width, length).extrude(height)

# Cut the cylinder with the rectangle
result = cylinder.cut(rectangle)

# Export the result as an STL file
result.val().exportStl("CoT.stl")