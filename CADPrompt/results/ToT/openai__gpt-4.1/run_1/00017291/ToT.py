import cadquery as cq

# Cube dimensions
cube_size = 0.747683

# Triangular prism dimensions
prism_base = prism_height = 0.498375  # base and height of triangle
prism_length = cube_size  # extrusion length

# Create the cube
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Create the right triangular prism in the XY plane, base along X, height along Y
prism_profile = (
    cq.Workplane("XY")
    .polyline([(0, 0), (prism_base, 0), (0, prism_height), (0, 0)])
    .close()
)
prism = prism_profile.extrude(prism_length)

# Move the prism to align two edges with the cube:
# Place its (0,0,0) corner at the (minX, minY, minZ) of the cube
prism = prism.translate((-(cube_size/2), -(cube_size/2), -(cube_size/2)))

# Combine the shapes so they touch
assembly = cube.union(prism)

# Export
assembly.val().exportStl("ToT.stl")