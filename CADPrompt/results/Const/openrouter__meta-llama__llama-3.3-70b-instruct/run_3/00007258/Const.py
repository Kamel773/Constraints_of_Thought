from cadquery import cq

# Define the dimensions of the rectangular prism
length = 0.19091
width = 0.01705
height = 0.75

# Create a rectangular prism with the given dimensions
prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Position the prism such that its center aligns with the origin in 3D space
prism = prism.translate((0, 0, -height/2))

# Export the prism as an STL file
prism.val().exportStl("Const.stl")