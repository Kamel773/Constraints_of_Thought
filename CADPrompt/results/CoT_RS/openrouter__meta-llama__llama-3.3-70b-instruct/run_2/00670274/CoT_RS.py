from cadquery import cq

# Define the main rectangle
result = (cq.Workplane("XY")
           .rect(0.333015, 0.908225)
           .extrude(0.006055))

# Define the cutout parameters
cutout_size = 0.090822

# Create cutouts at each corner
result = (result
           .faces("<Z")
           .rect(cutout_size, cutout_size)
           .cutThruAll())

result = (result
           .translate((0.333015 - cutout_size, 0.908225 - cutout_size, 0))
           .rect(cutout_size, cutout_size)
           .cutThruAll())

result = (result
           .translate((0, 0.908225 - cutout_size, 0))
           .rect(cutout_size, cutout_size)
           .cutThruAll())

result = (result
           .translate((0.333015 - cutout_size, 0, 0))
           .rect(cutout_size, cutout_size)
           .cutThruAll())

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")