import cadquery as cq

# Define basic dimensions
length = 0.75
width = 0.75
height = 0.1875
thickness = 0.1875  # Thickness of the 'L' arm

# Create the full rectangle and immediately extrude to solid
base = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the cutout rectangle for the 'L' shape, extruded to the same height
cutout = (
    cq.Workplane("XY")
    .rect(length - thickness, width - thickness)
    .translate((thickness / 2, thickness / 2, 0))
    .extrude(height)
)

# Subtract the cutout from the base to create the 'L' shape solid
l_shape_3d = base.cut(cutout)

# Export as STL
l_shape_3d.val().exportStl("CoT.stl")
