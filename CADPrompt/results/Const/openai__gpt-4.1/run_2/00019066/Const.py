import cadquery as cq

# Step 1: Define dimensions
length = 0.345   # length of base rectangle
width = 0.0024   # width of base rectangle
thickness = 0.0024  # base plate thickness (very thin)

# Step 2: Create and extrude the base rectangle
base_plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(thickness)
)

# Step 3: Define rod dimensions
rod_length = 0.00375    # along X or Y (short)
rod_width = 0.0075      # along Y or X (wider than length)
rod_height = 3 * length # rod stands vertically, height = 3 * base length = 1.035

# Step 4: Place the rod at one corner of the base, aligned and pointing up
# For clarity, let's place it at the (minimum X, minimum Y) corner of the base
# Base plate bottom left corner: (-(length/2), -(width/2), thickness)
rod = (
    cq.Workplane("XY")
    .transformed(offset=(
        -(length/2),
        -(width/2),
        thickness
    ))
    .box(rod_length, rod_width, rod_height, combine=False)
)

# Step 5: Fuse the rod and base plate
result = base_plate.union(rod)

# Export to STL
result.val().exportStl("Const.stl")