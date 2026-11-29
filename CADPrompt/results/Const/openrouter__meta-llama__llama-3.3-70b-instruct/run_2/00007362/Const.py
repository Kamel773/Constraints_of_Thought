from cadquery import cq

def create_rectangular_prism():
    # Define the dimensions of the rectangular prism.
    length = 0.75
    width = 0.06429
    height = 0.03929

    # Create a rectangular prism with the specified dimensions.
    rectangular_prism = cq.Workplane("XY").rect(length, width).extrude(height)

    # Position the prism such that its center aligns with the origin.
    rectangular_prism = rectangular_prism.translate((0, 0, -height/2)).translate((-length/2, -width/2, 0))

    return rectangular_prism

# Create the rectangular prism and export it as an STL file.
result = create_rectangular_prism().val()
result.exportStl("Const.stl")