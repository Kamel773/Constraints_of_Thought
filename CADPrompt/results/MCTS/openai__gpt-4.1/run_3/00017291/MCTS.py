import cadquery as cq

# Dimensions
cube_size = 0.747683
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size

# Create the cube
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Position the triangular prism so its edges align with the cube's edges
# Let's place the right triangle on the left (YZ) face of the cube, bottom-left corner.
# The base of the triangle is along Z, height along Y, and we extrude along X
# The cube spans from -cube_size/2 to +cube_size/2 in all axes
prism_sketch = (
    cq.Workplane("YZ")
    .moveTo(-cube_size/2, -cube_size/2)  # Move to the bottom-left corner of the left face
    .workplane(offset=-cube_size/2)      # at X = -cube_size/2
    .moveTo(0, 0)
    .lineTo(prism_base, 0)
    .lineTo(0, prism_height)
    .close()
    .extrude(prism_length, both=False, combine=False)
)
# Move the prism so its back face aligns with the left face of the cube
prism = prism_sketch.translate(( -cube_size/2, -cube_size/2, -cube_size/2 ))

# Combine the cube and prism into a single object
total = cube.union(prism)

# Export as STL
total.val().exportStl("MCTS.stl")