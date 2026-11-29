import cadquery as cq

# Define dimensions
length = 0.19091  # X direction
width = 0.01705  # Y direction
height = 0.75    # Z direction

# Create the rectangular prism centered at the origin
prism = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export to STL
prism.val().exportStl("CoT.stl")