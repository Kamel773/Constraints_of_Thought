from cadquery import cq

# Define the dimensions of the rectangular prism
length = 0.75
width = 0.06429
height = 0.03929

# Create a rectangular prism with the given dimensions
rectangular_prism = (cq.Workplane("XY").rect(width, length).extrude(height)).translate((0, 0, -height/2))

# Position the prism such that its center aligns with the origin
result = rectangular_prism.translate((0, 0, 0))

# Export the solid object as an STL file
result.val().exportStl("Const.stl")