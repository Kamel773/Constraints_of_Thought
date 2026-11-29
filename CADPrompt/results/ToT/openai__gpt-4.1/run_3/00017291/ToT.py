import cadquery as cq

# Cube dimensions
cube_size = 0.747683

# Prism base and height (right triangle)
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size  # Extrude along the cube's length

# Create the large cube
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Create the right triangular prism on XY plane at the origin
# The right triangle is defined by points (0,0), (base,0), (0,height)
triangle = (
    cq.Workplane("XY")
    .polyline([(0, 0), (prism_base, 0), (0, prism_height), (0, 0)])
    .close()
    .extrude(prism_length)
)

# Position the prism so that its (0,0) corner aligns with the (0,0,0) cube corner,
# and its extrusion runs along the X axis (matching the cube's X edge)
# The prism already starts at (0,0,0), so it is aligned with the cube at the origin.
# No translation needed.

# Combine the shapes
total = cube.union(triangle)

# Export to STL
total.val().exportStl("ToT.stl")