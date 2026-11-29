from cadquery import cq

def create_rectangular_prism():
    # Define the dimensions of the rectangular prism
    length = 0.75
    width = 0.0075
    height = 0.075

    # Create a rectangular prism with the given dimensions
    prism = cq.Workplane('XY').rect(length, width).extrude(height)

    # Position the prism such that its center aligns with the origin
    prism = prism.translate((0, 0, -height/2)).translate((-length/2, -width/2, 0))

    return prism

# Create and export the rectangular prism
prism = create_rectangular_prism()
prism.val().exportStl("Const.stl")