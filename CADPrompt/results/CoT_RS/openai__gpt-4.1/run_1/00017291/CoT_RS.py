import cadquery as cq

# Dimensions
cube_size = 0.747683
prism_base = 0.498375  # base and height of right triangle
prism_height = prism_base
prism_extrude = cube_size  # prism extrusion along X axis

# 1. Create the cube
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# 2. Create the right triangular prism profile
# We'll sketch in the XY plane: right triangle with legs along X and Y
triangle = (
    cq.Workplane("XY")
    .polyline([(0,0),(prism_base,0),(0,prism_height),(0,0)])
    .close()
    .extrude(prism_extrude)
)

# 3. Position the prism to touch and align two edges with the cube
# We'll put the prism so its (0,0,0) corner coincides with one corner of the cube
# Let's choose the cube's negative corner: (-cube_size/2, -cube_size/2, -cube_size/2)
prism_aligned = triangle.translate((-cube_size/2, -cube_size/2, -cube_size/2))

# 4. Combine the shapes into a single object (as an assembly or union)
result = cube.union(prism_aligned)

# 5. Export as STL
result.val().exportStl("CoT_RS.stl")
