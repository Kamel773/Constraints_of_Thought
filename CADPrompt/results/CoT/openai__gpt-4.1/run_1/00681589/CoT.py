import cadquery as cq

# Define the star points (closed polyline)
star_points = [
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
    (0.0, 0.07722659)  # Close the star
]

# Create the 2D star-shaped profile
star_profile = (
    cq.Workplane("XY")
    .polyline(star_points)
    .close()
)

# Extrude to 3D
star_3d = star_profile.extrude(0.0634998086654784)

# Scale the resulting solid (uniform scale)
scale_factor = 9.711714302145034
star_scaled = star_3d.val().scale(scale_factor)

# Export as STL
star_scaled.exportStl("CoT.stl")