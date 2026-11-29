from cadquery import cq

cq = cq

# Create a new CADQuery assembly
result = (cq.Workplane("XY")
           # Create the U-shaped sketch
           .rect(0.75, 0.3)
           # Fill in the empty space of the U-shape
           .rect(0.75, 0.15)
           # Close the open part of the U-shape with a rectangle
           .rect(0.75 + 0.45, 0.3)
           # Extrude the sketch to form a 3D object
           .extrude(0.15)
           # Add additional elements extending up to 0.45 units
           .faces("<Z")
           .workplane()
           .rect(0.75, 0.3)
           .extrude(0.3)
           )

# Save the output as an STL file
result.val().exportStl("ToT.stl")