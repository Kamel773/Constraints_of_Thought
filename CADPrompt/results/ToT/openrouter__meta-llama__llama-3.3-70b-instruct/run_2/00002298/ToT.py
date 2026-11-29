from cadquery import Assembly, Color,cq

def create_part():
    # Create a rectangular prism
    prism = (cq.Workplane("XY")
             .rect(0.75, 0.28043)
             .extrude(0.02045)
             )

    # Create a smaller rectangular cut-out
    cut_out = (cq.Workplane("XY")
               .rect(0.318403, 0.157741)
               .extrude(0.02045)
               )

    # Position the cut-out
    cut_out = cut_out.translate((0, 0.021963, 0))
    cut_out = cut_out.translate((0.75/2 - 0.318403/2, 0.28043/2 - 0.157741/2, 0))

    # Subtract the cut-out from the prism
    part = prism.cut(cut_out)

    # Rotate the part by -90 degrees around the x-axis
    part = part.rotate((1,0,0), (0,0,0), -90)

    # Adjust the position of the part
    part = part.translate((0, -0.75/2, 0.02045/2))

    return part

# Create and export the part
result = create_part().val().exportStl("ToT.stl")