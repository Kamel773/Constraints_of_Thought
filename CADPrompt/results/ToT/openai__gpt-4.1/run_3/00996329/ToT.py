import cadquery as cq

# Bracket dimensions (in units)
width = 0.333333
height = 0.083333
length = 0.75 - height  # 0.666667
thickness = height      # L-leg thickness

# Create the L shape as a 2D sketch
l_shape = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(length, 0)
    .lineTo(length, thickness)
    .lineTo(thickness, thickness)
    .lineTo(thickness, width)
    .lineTo(0, width)
    .close()
)

# Extrude to make the 3D bracket
bracket = l_shape.extrude(thickness)

# Export as STL
bracket.val().exportStl("ToT.stl")