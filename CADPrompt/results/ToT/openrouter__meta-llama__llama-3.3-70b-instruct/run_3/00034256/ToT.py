from cadquery import cq

# Create a new CADQuery assembly
assembly = cq.Workplane("XY")

# Create a U-shaped sketch
U_shape = (cq.Sketch()
           .rect(0.75, 0.3)
           .vertices()
           .fillet(0.05)
             )

# Fill in the empty space of the U-shape
filled_U_shape = U_shape.fillet(0.05)

# Close the open part of the U-shape with a rectangle
closed_U_shape = filled_U_shape

# Extrude the sketch to form a 3D object
result = (cq.Workplane("XY")
         .placeSketch(U_shape)
         .extrude(0.15)
           )

# Save the output as an STL file
result.val().exportStl("ToT.stl")