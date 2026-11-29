import cadquery as cq

# Define the star points as given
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
    (0.0, 0.0772265) # This closes the polyline
]

# Create the 2D star profile
star_profile = (
    cq.Workplane("XY")
    .polyline(star_points)
    .close()
)

# Extrude the sketch
extruded_star = star_profile.extrude(0.0634998086654784)

# Scale the model
scale_factor = 9.711714302145034
scaled_star = extruded_star.scale(scale_factor)

# Export to STL
# scale() returns a Workplane, so .val() returns a Solid for exportStl
scaled_star.val().exportStl("CoT.stl")
