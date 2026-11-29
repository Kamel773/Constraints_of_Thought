from cadquery import cq

# Create a rectangular prism
result = (cq.Workplane("XY")
           .rect(1, 0.1)
           .extrude(1.25)
           # Extrude the rectangle slightly
           .faces("<Z")
           .fillet(0.01)
           # Create a rectangular hole
           .workplane(centerOption="CenterOfMass")
           .moveTo(0.25, 0)
           .rect(0.5, 0.1)
           .extrude(-0.075)
           # Position the hole close to the bottom of the prism
           .translate((0, 0, 0.25))
           # Translate the entire structure for better positioning and visualization
           .translate((0.5, 0, 0.5))
           )

# Save the output as an STL file
result.val().exportStl("CoT.stl")