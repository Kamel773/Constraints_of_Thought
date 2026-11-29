from cadquery import cq

# Define the dimensions of the rectangle
length = 0.333333
width = 0.066667
height = 0.083333

cylinder_radius = width / 3
cylinder_height = 0.666667

cylinder_x_position = width / 2 + 0.001
cylinder_y_position = height

# Create the rectangular base plate
rectangle = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the cylinder
cylinder = (cq.Workplane("XY")
              .circle(cylinder_radius)
              .extrude(cylinder_height)
              .translate((cylinder_x_position, 0, cylinder_y_position)))

# Combine the rectangle and cylinder to form the final 3D model
model = rectangle.union(cylinder)

# Export the model as an STL file
model.val().exportStl("Const.stl")