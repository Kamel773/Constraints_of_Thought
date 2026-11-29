from cadquery import cq

# Define the main rectangle
result = (cq.Workplane("XY")
           .rect(0.333015, 0.908225)
           .extrude(0.006055)
           )

# Define the cutout parameters
cutout_size = 0.090822

# Create cutouts at each corner
result = (result
           .faces("+Z")  # Select the top face
           .fillet(0.001)  # Optional: fillet the edges for smoother corners
           .faces("+Z")  # Select the top face again
           .rect(cutout_size, cutout_size)
           .cutThruAll()
           .translate((0.333015 - cutout_size, 0, 0))  # Move to the right corner
           .rect(cutout_size, cutout_size)
           .cutThruAll()
           .translate((-0.333015 + cutout_size, 0, 0))  # Move back to the left corner and down
           .rect(cutout_size, cutout_size)
           .cutThruAll()
           .translate((0, -0.908225 + cutout_size, 0))  # Move to the bottom left corner
           .rect(cutout_size, cutout_size)
           .cutThruAll()
           )

# Export the result to an STL file
result.val().exportStl("CoT_RS.stl")