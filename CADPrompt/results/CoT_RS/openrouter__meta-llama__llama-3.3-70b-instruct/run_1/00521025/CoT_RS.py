from cadquery import cq

# Create a rectangular prism
result = (cq.Workplane("XY")
           .rect(1, 0.1)
           .extrude(1.25)
           # Extrude the rectangle slightly
           .faces("+Z")
           .fillet(0.01)
           # Create a rectangular hole
           .workplane(offset=0.25)
           .rect(0.5, 0.1)
           .extrude(-0.075)
           # Position the hole and translate the structure
           .translate((0, 0, 0))
           .translate((0.25, 0, 0))
           )

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")