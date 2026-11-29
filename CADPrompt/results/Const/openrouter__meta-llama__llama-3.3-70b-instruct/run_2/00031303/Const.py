from cadquery import cq

# Create a rectangular base plate with a length and width of 0.75 units.
result = cq.Workplane("XY").rect(0.75, 0.75).extrude(0.16071)

# Add a semi-circle with a diameter of 0.75 units at the bottom of the rectangle.
result = result.edges("<Y").fillet(0.0625)

# Create a circular cutout with a diameter of 0.1875 units (1/4th the size of the semi-circle's diameter) at the center of the semi-circle.
cutout = cq.Workplane("XY").circle(0.09375).extrude(0.16071)

# Subtract the circular cutout from the U-shaped sketch.
result = result.cut(cutout)

# Save the result as an STL file.
result.val().exportStl("Const.stl")