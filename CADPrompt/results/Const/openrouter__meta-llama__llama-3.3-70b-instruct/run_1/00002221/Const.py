from cadquery import cq

# Create the first extruded rectangle
rectangle1 = cq.Workplane("XY").rect(0.0625, 0.75).extrude(0.0034)

# Create the second extruded rectangle
rectangle2 = cq.Workplane("XY").rect(0.0625, 0.75).extrude(0.0034)

# Position the second rectangle perpendicular to the first rectangle
rectangle2 = rectangle2.rotate((0,0,1), (0,0,0), 90)

# Align the elongated edges of the two rectangles to form a right angle
rectangle2 = rectangle2.translate((0.0625, 0, 0))

# Combine the two rectangles into a single 3D model using Boolean union
result = rectangle1.union(rectangle2)

# Export the result as an STL file
result.val().exportStl("Const.stl")