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
    (0.0, 0.0772265)
]

# Create the 2D star profile
star_wire = (
    cq.Workplane("XY")
    .polyline(star_points)
    .close()
)

# Extrude the profile
star_3d = star_wire.extrude(0.0634998086654784)

# Scale the object using scale method on Shape (takes a single float for uniform scaling)
scale_factor = 9.711714302145034
star_scaled_shape = star_3d.val().scale(scale_factor)

# Export to STL using .val().exportStl
star_scaled_shape.exportStl("CoT.stl")