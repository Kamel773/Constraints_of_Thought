from cadquery import cq

# Create a workplane to build the object
workplane = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.09375)

# Cut out the triangle from the workplane
result = workplane.faces("<Z").rect(1.125, 1.3125).translate((0.375, 0, 0)).cutThruAll()

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")