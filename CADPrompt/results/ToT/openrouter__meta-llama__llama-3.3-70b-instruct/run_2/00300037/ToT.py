from cadquery import cq

def create_complex_object():
    # Create a U-shaped sketch
    U_shape = (cq.Workplane("XY")
                 .rect(0.75, 0.199115)
                 .extrude(0.165929)
                 )

    # Create two square sketches at the bottom left and bottom right corners
    square_left = (cq.Workplane("XY")
                   .moveTo(-0.375, -0.0995575)
                   .rect(0.126106, 0.225664)
                   .extrude(0.165929)
                   )

    square_right = (cq.Workplane("XY")
                    .moveTo(0.375 - 0.126106, -0.0995575)
                    .rect(0.126106, 0.225664)
                    .extrude(0.165929)
                    )

    # Combine all the shapes
    complex_object = U_shape.union(square_left).union(square_right)

    return complex_object

# Create and export the complex object
result = create_complex_object()
result.val().exportStl("ToT.stl")