import cadquery as cq

# Create a rectangular prism with the specified dimensions and position
length = 1.5
width = 0.83721
height = 0.07849

prism = (
    cq.Workplane('XY')
    .box(length, width, height, centered=(True, True, False))
)

# Export to STL
prism.val().exportStl('ToT.stl')