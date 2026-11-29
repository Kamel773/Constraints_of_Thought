from cadquery import cq

def create_part():
    # Create a rectangular prism
    part = (cq.Workplane("XY")
             .rect(0.75, 0.28043)
             .extrude(0.02045)
             )

    # Create a smaller rectangular cut-out
    cut_out = (cq.Workplane("XY")
                .rect(0.318403, 0.157741)
                .extrude(0.02045)
                )

    # Position the cut-out
    centered_x = 0.75 / 2 - 0.318403 / 2
    offset_y = 0.28043 / 2 + 0.021963 - 0.157741 / 2
    part = part.cut(cut_out.translate((centered_x, offset_y, 0)))

    # Rotate the part by -90 degrees around the x-axis
    part = part.rotate((1, 0, 0), (0, 0, 0), -90)

    # Adjust the position of the part
    part = part.translate((0, -0.28043/2, 0.02045/2))

    return part

# Save the output as an STL file
result = create_part().val().exportStl("ToT.stl")