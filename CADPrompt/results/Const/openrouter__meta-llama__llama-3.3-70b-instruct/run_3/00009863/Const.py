from cadquery import cq

# Define the dimensions of the rectangular prism
length = 1.5
width = 0.83721
height = 0.07849

# Create a rectangular prism with the specified dimensions
tmp = cq.Workplane("XY").rect(length, width).extrude(height)

# Position the prism such that its base is centered on the origin in the XY plane
tmp = tmp.translate((0, 0, height/2))

# Save the solid object to an STL file
tmp.val().exportStl("Const.stl")