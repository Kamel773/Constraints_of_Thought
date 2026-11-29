from cadquery import cq

def create_rectangular_prism():
    # Define the dimensions
    length = 0.75
    width = 0.0075
    height = 0.075

    # Create a rectangular prism
    prism = cq.Workplane('XY').rect(length, width).extrude(height)

    # Position the prism to align its center with the origin
    centered_prism = prism.translate((0, 0, -height/2)).translate((-length/2, -width/2, 0))

    return centered_prism

# Create the prism and export it to an STL file
prism = create_rectangular_prism()
prism.val().exportStl("Const.stl")