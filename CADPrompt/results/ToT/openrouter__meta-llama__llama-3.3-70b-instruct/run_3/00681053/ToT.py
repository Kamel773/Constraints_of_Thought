from cadquery import cq

# Create a new CADQuery assembly
# assembly = cq.Assembly()  # This line is not necessary for this example

# Draw the first rectangle
rect1 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)

# Draw the second rectangle
rect2 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)

# Rotate and position the second rectangle to form an obtuse angle
rect2 = rect2.rotate((0, 0, 1), (0, 0, 0), 120).translate((0.230385, 0, 0))

# Combine the two rectangles into a single object
book = rect1.union(rect2)

# Export the 3D object as an STL file
book.val().exportStl("ToT.stl")