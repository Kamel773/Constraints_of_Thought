from cadquery import cq

def create_u_shape():
    # Create the main rectangular block
    main_block = (cq.Workplane("XY")
                    .rect(0.75, 0.5)
                    .extrude(0.75))

    # Create the smaller rectangular cutout
    cutout = (cq.Workplane("XY")
               .rect(0.25, 0.5)
               .translate((0.25, 0, 0.75))
               .extrude(-0.25))

    # Subtract the cutout from the main block to create the U-shape
    u_shape = main_block.cut(cutout)

    return u_shape

# Create and export the U-shape
result = create_u_shape()
result.val().exportStl("ToT.stl")