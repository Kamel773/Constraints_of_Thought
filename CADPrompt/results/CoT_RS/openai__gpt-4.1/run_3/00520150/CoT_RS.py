import cadquery as cq

# Dimensions
length = 0.75     # Overall length
width = 0.75      # Overall width
height = 0.1875   # Extrude height
thickness = 0.25  # Thickness of 'L' arms

# Create the full rectangle and immediately extrude to make a solid
rect = cq.Workplane("XY").rect(length, width).extrude(height)
# Create the cutout rectangle as a solid in the same plane and extrude
cutout = (
    cq.Workplane("XY")
    .rect(length - thickness, width - thickness)
    .translate(((thickness)/2, (thickness)/2, 0))
    .extrude(height)
)
# Subtract the cutout from the main rectangle to get 'L' shape
l_shape = rect.cut(cutout)

# Export to STL
l_shape.val().exportStl("CoT_RS.stl")
