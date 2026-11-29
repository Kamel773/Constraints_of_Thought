from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.75)

# Sketch another rectangle with dimensions 0.25 units in length and 0.5 units in height
# Position this rectangle in the middle of the first rectangle, aligned with the top edge
result = result.faces("<Z").workplane().rect(0.25, 0.5).extrude(-0.25)

# Save the output as an STL file
result.val().exportStl("CoT.stl")