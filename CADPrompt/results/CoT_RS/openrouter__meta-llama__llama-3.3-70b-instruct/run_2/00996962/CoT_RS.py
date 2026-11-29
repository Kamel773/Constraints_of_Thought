from cadquery import cq

# Define the dimensions
length = 1.5
width = 2/3 * length
height = 0.078171
groove_length = 0.085714
groove_start =0.685714

groove_height = height

# Create the main rectangle
result = (cq.Workplane("XY")
           .rect(length, width)
           .extrude(height)
           )

# Create the groove
result = (result
           .faces("<Z")
           .workplane()
           .rect(groove_length, groove_height)
           .translate((groove_start - length/2, 0, 0))
           .cutThruAll()
           )

# Save the result
result.val().exportStl("CoT_RS.stl")