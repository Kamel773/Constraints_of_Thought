import cadquery as cq

# Create a rectangular prism (box) with the specified dimensions
length = 0.75      # along X
width = 0.06429    # along Y
height = 0.03929   # along Z

# The box() function creates a box centered at the origin by default
prism = cq.Workplane("XY").box(length, width, height)

# Export the result as an STL file
prism.val().exportStl("CoT.stl")