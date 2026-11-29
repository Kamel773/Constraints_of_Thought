from cadquery import cq

# Define the dimensions of the rectangular prism
length = 0.75
width = 0.06429
height = 0.03929

# Create a rectangular prism with the given dimensions
prism = (cq.Workplane("XY")
           .rect(length, width)
           .extrude(height)
           )

# Position the prism such that its center aligns with the origin
prism = prism.translate((0, 0, -height/2))

# Export the solid object as an STL file
prism.val().exportStl("Const.stl")