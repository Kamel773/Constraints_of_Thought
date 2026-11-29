import cadquery as cq

# Step 1: Define the 2D polyline for the star shape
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

# Create the 2D profile
star_sketch = (
    cq.Workplane("XY")
    .polyline(star_points)
    .close()
)

# Step 2: Extrude the closed profile
extruded_star = star_sketch.extrude(0.0634998086654784)

# Step 3: Uniformly scale the entire object
# .scale() expects a single float for uniform scaling
scale_factor = 9.711714302145034
scaled_star = extruded_star.val().scale(scale_factor)

# Export the result as STL
scaled_star.exportStl("Const.stl")