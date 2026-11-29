from cadquery import cq

cq = cq
# Sketch a rectangle with the given dimensions
result = (cq.Sketch()
           .rect(0.448905, 0.75)
             # Create two symmetrical rectangular holes with rounded corners
           .rect(0.104015 + 0.328467 / 2, 0.229927 / 2, mode='s')
             # Select the last rectangle for fillet operation
           .vertices()
           .fillet(0.01)
             # Extrude the sketch to form the 3D object
           .extrude(0.136861))

# Save the output as an STL file
result.val().exportStl("ToT.stl")