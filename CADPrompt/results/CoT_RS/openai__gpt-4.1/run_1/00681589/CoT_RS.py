import cadquery as cq

# Define the star points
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
    (0.0, 0.07722659)  # Closing point fixed
]

# Make the star sketch
star = (
    cq.Workplane("XY")
    .polyline(star_points)
    .close()
    .extrude(0.0634998086654784)
)

# Apply uniform scaling
scale_factor = 9.711714302145034
star = star.scale(scale_factor)

# Export to STL
star.val().exportStl("CoT_RS.stl")
