import cadquery as cq

# Step 1: Define dimensions
cube_size = 0.747683
prism_base = 0.498375
prism_height = 0.498375
prism_extrude = cube_size

# Step 2: Create the main cube
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Step 3: Define the right triangle for the prism base (in XY plane, bottom left at (0,0))
triangle_points = [
    (0, 0),  # lower left
    (prism_base, 0),  # lower right
    (0, prism_height),  # upper left
]

# Step 4: Extrude the triangle to make the prism
prism_2d = cq.Workplane("XY").polyline(triangle_points).close()
prism = prism_2d.extrude(prism_extrude)

# Step 5: Position the prism so its bottom and left edges are flush with the cube's bottom and left faces
# The cube's bottom left rear corner is at (-cube_size/2, -cube_size/2, -cube_size/2)
# The prism is created with its base at (0,0,0), so translate it to match
prism = prism.translate((
    -cube_size/2,        # align left edge
    -cube_size/2,        # align bottom edge
    -cube_size/2         # align rear (Z) face
))

# Step 6: Combine both solids into one object without merging them
def make_composite():
    # Use a MultiUnion to ensure both are part of the same object
    return cq.Assembly().add(cube).add(prism)

# Create the final composite solid
# For STL export, we need a single solid. Use union, since touch but no intersection.
result = cube.union(prism)

# Export to STL
result.val().exportStl("Const.stl")