import cadquery as cq

# Dimensions
length = 0.75
width = 0.75
height = 0.1875
thickness = 0.1875  # Thickness of the L arms

# Create the L shape by combining two boxes
l_shape = (
    cq.Workplane("XY")
    .box(thickness, width, height, combine=False)
    .union(
        cq.Workplane("XY").box(length, thickness, height, combine=False).translate(((length-thickness)/2, (width-thickness)/2, 0))
    )
    .translate(((length-thickness)/2, 0, 0))
)

l_shape.val().exportStl("ToT.stl")