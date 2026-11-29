from cadquery import cq

# Create the base rectangle
result = (cq.Workplane("XY")
           .rect(0.5, 0.75)
           .extrude(0.15)
           # Create the upper rectangle
           .workplane(offset=0.15)
           .rect(0.5, 0.35)
           .extrude(0.15)
           # Create a circular hole through the center of the upper block
           .workplane(offset=-0.15)
           .circle(0.1).extrude(0.3)
           # Align the model with the origin
           .translate((-(0.5/2), -(0.75/2), -(0.15+0.15)/2)))

# Save the model as an STL file
result.val().exportStl("CoT_RS.stl")