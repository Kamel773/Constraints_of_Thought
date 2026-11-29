from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.09375)

# Cut out a large right triangle from the bottom-right corner of the rectangle
result = result.faces("<Z").workplane().moveTo(1.5 - 1.3125, 0).lineTo(1.5,1.5 - 1.125).lineTo(1.5 - 1.3125, 0).close().cutThruAll()

# Save the result to an STL file
result.val().exportStl("CoT.stl")