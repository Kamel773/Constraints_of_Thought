from cadquery import cq

cq = cq

# Create a new CADQuery assembly
result = cq.Workplane("XY").moveTo(0, 0).line(0.024896, 0).threePointArc((0.024896/2, 0.752339/4), (0.024896, 0.752339/2))

# Add a spline to create the curved section of the L shape
result = result.spline([(0.024896, 0.752339/2), (0, 0.752339)],
                       [(0.024896/2, 0.752339/4), (0.024896, 0.752339/2)])

# Add a line to create the straight section of the L shape
result = result.line(0, 0.752339 - 0.752339/2)

# Close the sketch
result = result.close()

# Extrude the sketch to create the 3D object
result = result.extrude(0.018672)

# Export the result as an STL file
result.val().exportStl("ToT.stl")