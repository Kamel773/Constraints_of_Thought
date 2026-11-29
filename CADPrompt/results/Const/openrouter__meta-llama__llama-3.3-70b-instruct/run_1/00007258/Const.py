from cadquery import cq

def create_rectangular_prism():
    # Define the dimensions of the rectangular prism
    length = 0.19091
    width = 0.01705
    height = 0.75

    # Create a rectangular prism with the specified dimensions
    prism = (cq.Workplane("XY")
               .rect(length, width)
               .extrude(height)
              )

    # Position the prism such that its center aligns with the origin in 3D space
    centered_prism = prism.translate((0, 0, -height/2))

    return centered_prism

# Create and export the rectangular prism
prism = create_rectangular_prism()
prism.val().exportStl("Const.stl")