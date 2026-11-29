from cadquery import cq

# Create a rectangular prism
result = (cq.Workplane("XY")
           .rect(1, 0.1)
           .extrude(1.25)
           # Extrude the rectangle slightly
           .faces("+Z")
           .wires()
           .toPending()
           .extrude(0.01)
           # Create a rectangular hole
           .faces("-Z")
           .workplane(centerOption="CenterOfMass")
           .rect(0.5, 0.1)
           .extrude(-0.075)
           # Position the hole
           .translate((0, 0, 0.25))
           # Translate the entire structure
           .translate((0.5, 0, 0.5))
           )

# Export the result to an STL file
result.val().exportStl("ToT.stl")