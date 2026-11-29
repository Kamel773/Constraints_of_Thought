import cadquery as cq

# Step 1: Create the base square and extrude
base = (
    cq.Workplane("XY")
    .rect(0.75, 0.75)
    .extrude(0.25)
)

# Step 2: Position for the small square's bottom-left corner
# The large square's top-right corner is at (0.75/2, 0.75/2) = (0.375, 0.375)
# The small square's top-right corner should coincide with this point
small_size = 0.15
small_corner = 0.75 / 2  # 0.375
# The small square's bottom-left corner is (0.375 - 0.15, 0.375 - 0.15) = (0.225, 0.225)
small_start_x = small_corner - small_size
small_start_y = small_corner - small_size

# Step 3: Cut the small square negatively extruded downward from the top face
result = (
    base
    .faces("+Z")
    .workplane(centerOption="ProjectedOrigin")
    .transformed(offset=(small_start_x, small_start_y, 0))
    .rect(small_size, small_size)
    .cutBlind(-0.5)
)

# Step 4: Export to STL
result.val().exportStl("ToT.stl")