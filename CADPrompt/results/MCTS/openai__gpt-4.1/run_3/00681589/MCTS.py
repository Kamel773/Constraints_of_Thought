import cadquery as cq

# Define the star-shaped coordinates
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
    (0.0, 0.07722659)
]

# Create 2D profile and extrude
result = (
    cq.Workplane("XY")
    .polyline(star_points)
    .close()
    .extrude(0.0634998086654784)
)

# The Shape.scale method expects a single float scale factor, not a tuple.
# For uniform scaling, use a single float.
# If you want to scale non-uniformly, use .transformShape with a custom matrix or scale the individual coordinates before modeling.

# Here, perform uniform scaling:
scale_factor = 9.711714302145034
scaled_result = result.val().scale(scale_factor)

# Export as STL
scaled_result.exportStl("MCTS.stl")