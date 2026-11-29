import cadquery as cq

# Create a rectangular prism with the specified dimensions, centered at the origin
length = 0.75      # along X
width = 0.06429    # along Y
height = 0.03929   # along Z

prism = (
    cq.Workplane('XY')
    .box(length, width, height, centered=(True, True, True))
)

# Export as STL
prism.val().exportStl('CoT.stl')