import cadquery as cq

# Cube dimensions
cube_size = 0.747683

# Prism dimensions
prism_base = 0.498375  # base of triangle
prism_height = 0.498375  # height of triangle
prism_length = cube_size  # extrusion along Z

# Create the cube
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Define the right triangle for the prism in the XY plane
triangle_points = [
    (0, 0),
    (prism_base, 0),
    (0, prism_height)
]

# Create the triangular prism
prism = (
    cq.Workplane("XY")
    .polyline(triangle_points)
    .close()
    .extrude(prism_length)
)

# Position the prism so that two of its edges align with the cube's edges: place it at one corner
# Let's align the prism's (0,0,0) to the cube's (0,0,0)

assembly = cube.union(prism)

# Export the result
assembly.val().exportStl("CoT_RS.stl")
