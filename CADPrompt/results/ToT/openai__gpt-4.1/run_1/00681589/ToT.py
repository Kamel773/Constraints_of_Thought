import cadquery as cq

# Define the star points
points = [
    (0, 0.07722659),
    (0.01489577, 0.03904715),
    (0.07129721, 0.03904715),
    (0.01778815, 0.01070181),
    (0.05105054, -0.0378901),
    (0, -0.0083879),
    (-0.0539429, -0.03470857),
    (-0.02183747, 0.006074),
    (-0.07071871, 0.02429601),
    (-0.01865585, 0.036444),
    (0.0, 0.07722659)  # Ensures closure
]

# Start a workplane and create the star polyline
# Apply scaling by multiplying coordinates and extrusion value
scale_factor = 9.711714302145034
scaled_points = [(x * scale_factor, y * scale_factor) for x, y in points]
extrude_height = 0.0634998086654784 * scale_factor

result = (
    cq.Workplane("XY")
    .polyline(scaled_points)
    .close()
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("ToT.stl")