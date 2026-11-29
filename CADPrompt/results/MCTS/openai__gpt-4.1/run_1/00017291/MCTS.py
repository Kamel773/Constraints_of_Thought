import cadquery as cq

# Dimensions
cube_size = 0.747683
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size

# Create the cube
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Create the right triangle profile for the prism
# We'll sketch the triangle on the YZ plane and extrude along X
# The triangle will be at the origin so its two legs are along the Y and Z axes
triangle = (
    cq.Workplane("YZ")
    .polyline([(0,0), (prism_base,0), (0,prism_height), (0,0)])
    .close()
)
# Extrude to make the prism
prism = triangle.extrude(prism_length)

# Position the prism so that its (0,0,0) aligns with the cube's (0,0,0),
# so that two edges of the prism touch two cube edges
# No translation necessary if both are created at origin

# Combine the cube and prism
result = cube.union(prism)

# Export the result
result.val().exportStl("MCTS.stl")