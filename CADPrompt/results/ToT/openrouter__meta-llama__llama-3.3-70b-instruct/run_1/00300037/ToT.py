from cadquery import cq

def create_complex_object():
    # Create a U-shaped sketch
    u_shape = (cq.Workplane("XY")
                 .rect(0.75, 0.199115)
                 .extrude(0.165929)
                 # Create a hole for the U-shape
                 .faces("<Z")
                 .workplane()
                 .rect(0.75 - 2 * 0.05, 0.199115 - 2 * 0.05)
                 .extrude(0.165929))

    # Create two square sketches at the bottom left and bottom right corners
    square_left = (cq.Workplane("XY")
                   .moveTo(-0.05 + 0.05, -0.05)
                   .rect(0.126106, 0.225664)
                   .extrude(0.165929))

    square_right = (cq.Workplane("XY")
                    .moveTo(0.75 - 0.05 - 0.126106, -0.05)
                    .rect(0.126106, 0.225664)
                    .extrude(0.165929))

    # Combine all objects
    complex_object = u_shape.union(square_left).union(square_right)

    return complex_object

# Create the complex object and export as STL
result = create_complex_object()
result.val().exportStl("ToT.stl")