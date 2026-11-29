import cadquery as cq

# Dimensions
length = 1.5
width = 0.83721
height = 0.07849

# Create the rectangular prism with the specified dimensions
# The box is centered at the origin by default in CQ, so to place its base on XY and center it on the origin,
# we move it up by half the height.
prism = (
    cq.Workplane("XY")
    .box(length, width, height)
    .translate((0, 0, height / 2))
)

# Export as STL
prism.val().exportStl("Const.stl")