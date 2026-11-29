import cadquery as cq

# Step 1: Define the large cube as the main reference body.
cube_length = 0.747683
cube = cq.Workplane("XY").box(cube_length, cube_length, cube_length, centered=(True, True, False))

# Step 2: Calculate the triangular prism's size
prism_base = 0.498375  # base of the right triangle
prism_height = 0.498375  # height of the right triangle
prism_length = cube_length  # extrusion length equals cube length

# Step 3: Create the right triangular prism
# The triangle base will be along X, height along Y, the prism extruded along Z
prism_sketch = (
    cq.Workplane("XY")
    .polyline([(0, 0), (prism_base, 0), (0, prism_height), (0, 0)])
    .close()
)
prism = prism_sketch.extrude(prism_length)

# Step 4: Position the prism so that its right-angle vertex (0,0,0) aligns with the bottom-front-left corner of the cube.
# The cube is centered in X and Y, but sits on Z=0
# Its bottom-front-left corner is:
#   X: -cube_length/2
#   Y: -cube_length/2
#   Z: 0
# We want the prism's right-angle vertex (0,0,0) to align there.
# So we move the prism to (-cube_length/2, -cube_length/2, 0)
prism = prism.translate(( -cube_length/2, -cube_length/2, 0 ))

# Step 5: Combine the two shapes into a single object (for display or export)
# They are touching but not intersecting.
assembly = cube.union(prism)

# Export
assembly.val().exportStl("Const.stl")