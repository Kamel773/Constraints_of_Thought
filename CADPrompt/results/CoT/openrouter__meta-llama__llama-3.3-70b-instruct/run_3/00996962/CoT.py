from cadquery import cq

# Define the length and width of the rectangular plate
length = 1.5
width = length * (2/3)
height =0.078171

groove_length = 0.085714
groove_height = height
groove_position =0.685714

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(length, width).extrude(height)

# Sketch the smaller rectangle for the groove
groove = (cq.Workplane("XY")
              .rect(groove_length, groove_height)
              .translate((groove_position - (length / 2) + (groove_length / 2), 0, 0))
              .extrude(-height))

# Subtract the groove from the rectangular plate
result = result.cut(groove)

# Save the result as an STL file
result.val().exportStl("CoT.stl")