import cadquery as cq

# Dimensions
total_length = 0.75
height = 0.083333
width = 0.333333
length = total_length - height  # 0.666667
thickness = height  # Extrusion thickness equals height

# Create L-shaped 2D sketch
result = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (length, 0),
        (length, height),
        (height, height),
        (height, width),
        (0, width),
        (0, 0)
    ])
    .close()
    .extrude(thickness)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")