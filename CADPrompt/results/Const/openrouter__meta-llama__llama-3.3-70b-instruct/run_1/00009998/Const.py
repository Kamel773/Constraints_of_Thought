from cadquery import cq

# Define the dimensions of the rectangular base plate
length = 0.333333
width = 0.066667
height = 0.083333

# Define the dimensions of the cylinder
radius = width / 3
radius = 0.022222  # override the calculated radius with the specified value
cylinder_height = 0.666667

# Create the rectangular base plate
rect = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the cylinder
cyl = cq.Workplane("XY").circle(radius).extrude(cylinder_height)

# Position the cylinder on one side of the rectangle, close to the edge and protruding from the top surface
combined = rect.union(cyl.translate((length - radius * 2, -width / 2, height)))

# Export the combined solid as an STL file
combined.val().exportStl("Const.stl")