from cadquery import cq

def create_rectangular_prism():
    # Define the dimensions of the rectangular prism
    length = 0.61135  # meters
    width = 0.36026   # meters
    height = 0.33843  # meters

    # Create a rectangular prism with the specified dimensions
    rectangular_prism = (cq.Workplane("XY")
                         .rect(length, width)
                         .extrude(height))

    # Center the rectangular prism at the origin
    centered_prism = rectangular_prism.translate((0, 0, -height/2))

    return centered_prism

# Create the rectangular prism and export it as an STL file
result = create_rectangular_prism().val()
result.exportStl("Const.stl")