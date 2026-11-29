from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.125, 1.5).extrude(0.06)

# Select the top face of the base object
result = result.faces(">Z").workplane()

# Sketch the smaller rectangle on the top face of the base object
result = result.rect(0.3825, 0.7575).cutBlind(-0.03)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")