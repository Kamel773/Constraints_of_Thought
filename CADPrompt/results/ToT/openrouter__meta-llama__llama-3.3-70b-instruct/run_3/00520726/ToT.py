from cadquery import cq

# Create a rectangular block
result = (cq.Workplane("XY")
           .rect(0.5, 0.5)
           .extrude(0.633333)
           # Add a cylinder on top of the block
           .faces(">Z")
           .circle(0.158333)
           .extrude(0.116667)
           # Hollow out a portion from the bottom of the rectangle
           .faces("<Z")
           .rect(0.411666, 0.411666)
           .extrude(-0.583333)  # -0.533333 - 0.05
           # Translate the entire model
           .translate((0, 0, -0.633333))
           )

# Save the output as an STL file
result.val().exportStl("ToT.stl")