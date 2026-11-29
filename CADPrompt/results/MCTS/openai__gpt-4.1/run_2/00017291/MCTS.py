import cadquery as cq

# Dimensions
cube_size = 0.747683
prism_base = 0.498375
prism_height = 0.498375
prism_extrude = cube_size

# Create the main cube
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Position the triangular prism so that two of its edges align with the cube's edges
# We'll build the triangle on the YZ plane at X = cube_size / 2 (right face of the cube)
# The right triangle will have its right angle at the corner (Y = -cube_size/2, Z = -cube_size/2)
prism_sketch = (
    cq.Workplane("YZ")
    .moveTo(-cube_size/2, -cube_size/2)  # Move to the bottom-left corner of the right face
    .lineTo(-cube_size/2 + prism_base, -cube_size/2)  # base along +Y
    .lineTo(-cube_size/2, -cube_size/2 + prism_height)  # height along +Z
    .close()
)

# Extrude the right triangle along X to form the prism
prism = prism_sketch.extrude(prism_extrude)

# Move the prism so its back face aligns with the right face of the cube
# The prism was extruded in +X from X = -cube_size/2, so we need to move it by cube_size/2 along X
prism = prism.translate((cube_size/2, 0, 0))

# Combine the cube and the prism
result = cube.union(prism)

# Export to STL
result.val().exportStl("MCTS.stl")