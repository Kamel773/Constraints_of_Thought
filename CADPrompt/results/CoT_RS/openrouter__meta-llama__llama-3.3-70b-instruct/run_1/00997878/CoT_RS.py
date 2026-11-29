from cadquery import cq

# Create a new CadQuery object
result = (cq.Workplane("XY")
         .rect(0.448905, 0.75)
         .extrude(0.136861)  # First, extrude the workplane to create faces
         .faces('>Z')  # Now we can select the top face
         .fillet(0.01)  # Apply a fillet to the selected face
         .rect(0.328467, 0.229927).center(0.104015, 0).arrayX(2, 1, True)  # Create holes
         .cut()  # Use 'cut' method to subtract the holes from the solid
        )

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")