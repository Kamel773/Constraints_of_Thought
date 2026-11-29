import cadquery as cq

# Dimensions
length = 0.75      # total length
width = 0.75       # total width
height = 0.1875    # extrusion height
thickness = 0.25   # thickness of the L arms

# Create the full rectangle
rect = cq.Workplane("XY").box(length, width, height)
# Create the cutout rectangle to form the L shape
cutout = (
    cq.Workplane("XY")
    .transformed(offset=( (length-thickness)/2, (width-thickness)/2, 0 ))
    .box(length-thickness, width-thickness, height+0.01, centered=(True, True, True))
)
# Subtract the cutout from the main shape
l_shape = rect.cut(cutout)

# Export to STL
l_shape.val().exportStl("CoT_RS.stl")