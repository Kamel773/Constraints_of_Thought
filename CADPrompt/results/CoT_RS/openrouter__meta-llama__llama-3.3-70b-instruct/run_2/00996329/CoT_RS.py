from cadquery import cq

# Define the dimensions of the bracket
width = 0.333333
height = 0.083333
length = 0.75 - height

# Create a sketch of an 'L'
result = (cq.Workplane("XY")
           .rect(width, height)
           .extrude(length))

# Create the L-shaped bracket by combining two rectangles
L_bracket = (cq.Workplane("XY")
              .rect(width, height)
              .extrude(length)
              .edges("<Z")
              .rect(width, height)
              .extrude(-height))

# Save the result as an STL file
L_bracket.val().exportStl("CoT_RS.stl")