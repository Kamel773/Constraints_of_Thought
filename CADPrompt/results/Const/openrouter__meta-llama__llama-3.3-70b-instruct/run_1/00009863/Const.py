from cadquery import cq

# Define the dimensions of the rectangular prism
length = 1.5
width = 0.83721
height = 0.07849

# Create a rectangular prism with the specified dimensions
def create_prism(length, width, height):
    # Create a workplane at the origin
    workplane = cq.Workplane("XY")

    # Create a rectangular prism centered on the origin
    prism = workplane.rect(length / 2, width / 2).extrude(height)

    return prism

# Position the prism's base centered on the origin in the XY plane
prism = create_prism(length, width, height)

# Ensure the prism is aligned with the Z-axis
# This is already the case since we created the prism using the XY workplane

# Export the prism as an STL file
prism.val().exportStl("Const.stl")