from cadquery import cq

def create_rectangular_object():
    # Define the main rectangle
    rect = (cq.Workplane("XY")
              .rect(0.333015, 0.908225)
              .extrude(0.006055))

    # Define the small square cutouts at each corner
    cutout_size = 0.090822
    cutout = (cq.Workplane("XY")
                .rect(cutout_size, cutout_size)
                .extrude(0.006055))

    # Position the cutouts at each corner and subtract from the main rectangle
    result = (rect
               - cutout.translate((0, 0))
               - cutout.translate((0.333015 - cutout_size, 0))
               - cutout.translate((0, 0.908225 - cutout_size))
               - cutout.translate((0.333015 - cutout_size, 0.908225 - cutout_size)))

    return result

# Save the output as an STL file
result = create_rectangular_object()
result.val().exportStl("ToT.stl")