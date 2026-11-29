import cadquery as cq

# Step 1: Define the main cube with specified dimensions
cube_size = 0.747683
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Step 2: Define the right triangular prism's 2D profile
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size  # extrusion length

# The right triangle is defined with its right-angle at (0,0),
# base along +X, height along +Y
triangle_pts = [
    (0, 0),
    (prism_base, 0),
    (0, prism_height)
]

# Step 3: Extrude the triangle profile to create the prism
prism = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
    .extrude(prism_length)
)

# Step 4: Position the prism so its right-angle vertex coincides with one vertex of the cube
# and its legs align with the cube's X and Y edges (origin)
# The cube is centered at (0,0,0), so its min corner is at (-cube_size/2, -cube_size/2, -cube_size/2)
# The prism is created with its right angle at (0,0,0), and extruded along Z
# To align the prism's extrusion with the cube's X axis, we need to rotate the prism
# and reposition it.
# But according to the constraints, the prism's extrusion is along the same axis as the cube's length (X axis).
# So the triangle is sketched in the YZ plane and extruded along X.

# Let's redo the prism creation to extrude along X:
prism_profile = (
    cq.Workplane("YZ")
    .moveTo(0, 0)
    .lineTo(prism_base, 0)
    .lineTo(0, prism_height)
    .close()
)
prism = prism_profile.extrude(prism_length)

# Now, the prism's right angle is at (0,0,0) in YZ, and it's extruded along +X
# Let's translate the prism so its right angle coincides with the cube's (-x,-y,-z) corner
cube_corner = (-cube_size/2, -cube_size/2, -cube_size/2)
prism = prism.translate(cube_corner)

# Step 5: Combine both solids (they should be just touching at the vertex, no overlap)
result = cube.union(prism)

# Export the result
result.val().exportStl("Const.stl")