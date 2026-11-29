from cadquery import cq

# Create a rectangle
result = cq.Workplane("XY").rect(0.9, 1.5).extrude(0.75)

# Add a circular hole with a diameter of0.45 units in the middle of the rectangle
# The hole is offset by 0.075 units from the center towards the left
result = result.faces("+Z").workplane().move(-0.075,0).hole(0.225)

# Save the output as an STL file
result.val().exportStl("CoT.stl")