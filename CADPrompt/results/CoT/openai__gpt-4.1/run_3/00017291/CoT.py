import cadquery as cq

# Cube dimensions
cube_size = 0.747683

# Triangular prism dimensions
prism_base = 0.498375  # base and height of the right triangle
prism_extrude = cube_size  # extrusion length, same as cube size

# Create the large cube
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Create the right triangular prism on the XY plane at the origin
triangle = (
    cq.Workplane("XY")
    .polyline([(0,0), (prism_base,0), (0,prism_base), (0,0)])
    .close()
    .extrude(prism_extrude)
)

# Position the prism to touch the cube so that two edges align
# We'll align the prism such that its (0,0,0) point aligns with the (0,0,0) of the cube
# and extrude along Z (same as cube's Z), so both sit at the origin
# (no movement needed)

# Combine the two shapes
result = cube.union(triangle)

# Export to STL
result.val().exportStl("CoT.stl")