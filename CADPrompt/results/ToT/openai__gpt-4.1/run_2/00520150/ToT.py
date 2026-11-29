import cadquery as cq

# Dimensions
length = 0.75     # long leg length
width = 0.75      # long leg width
height = 0.1875   # extrusion height
thickness = 0.1875  # thickness of the 'L' arms

# Create the 'L' shape by subtracting a rectangle from a larger rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .rect(length - thickness, width - thickness)
    .extrude(height)
)

# Export to STL
result.val().exportStl("ToT.stl")