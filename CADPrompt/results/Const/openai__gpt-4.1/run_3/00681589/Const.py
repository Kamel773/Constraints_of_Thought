import cadquery as cq

# Step 1: Define the 2D star profile using the provided coordinates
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
    (0.0, 0.0772265)  # Note: last point closes the polyline
]

# Create the 2D profile
star_profile = (
    cq.Workplane("XY")
    .polyline(star_points)
    .close()
)

# Step 2: Extrude the profile to create a 3D star
extrude_height = 0.0634998086654784
star_3d = star_profile.extrude(extrude_height)

# Step 3: Uniformly scale the entire model
scale_factor = 9.711714302145034
star_3d_solid = star_3d.val()
# .scale expects a single float for uniform scaling, not a tuple
star_3d_solid_scaled = star_3d_solid.scale(scale_factor)

# Export the solid as STL using the val().exportStl method
star_3d_solid_scaled.exportStl("Const.stl")