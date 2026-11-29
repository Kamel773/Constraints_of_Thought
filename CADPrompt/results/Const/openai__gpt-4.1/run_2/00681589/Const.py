import cadquery as cq

# Step 1: Define the ordered list of 2D points for the star shape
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
    (0.0, 0.0772265)
]

# Step 2: Create a 2D closed polyline from the points
star_sketch = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Step 3: Extrude the 2D star sketch along Z-axis
star_solid = star_sketch.extrude(0.0634998086654784)

# Step 4: Uniformly scale the entire extruded star
scale_factor = 9.711714302145034
# The correct method is to supply a single tuple of factors for (x, y, z)
scaled_star_shape = star_solid.val().scale((scale_factor, scale_factor, scale_factor))

# Export as STL
scaled_star_shape.val().exportStl("Const.stl")