import cadquery as cq

# Dimensions
length = 0.75
width = 0.75
height = 0.1875
thickness = 0.1875  # Thickness of the 'L' arms

# Create the base rectangle
base = cq.Workplane("XY").rect(length, width)

# Create inner cutout rectangle to make the 'L' shape
cutout = cq.Workplane("XY").rect(length - thickness, width - thickness).translate((thickness/2, thickness/2, 0))

# Subtract cutout from base
l_shape = base.extrude(height).cut(cutout.extrude(height))

# Export to STL
l_shape.val().exportStl("ToT.stl")