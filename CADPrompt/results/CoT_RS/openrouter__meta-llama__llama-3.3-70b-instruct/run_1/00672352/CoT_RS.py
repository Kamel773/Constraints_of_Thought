from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.375).extrude(0.015611)

# Add a small circular hole in the top right corner
result = result.faces("<Z").workplane().moveTo(0.75 - 0.09375/ 2 - 0.015625,0.375 - 0.09375/ 2 - 0.015625).circle(0.09375 / 2).cutThruAll()

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")