import cadquery as cq

# Step 1: Create the main rectangle as a flat plate
main_length = 0.75
main_width = 0.75
main_height = 0.00195
main_plate = (
    cq.Workplane("XY")
    .box(main_length, main_width, main_height, combine=True)
)

# Step 2: Define the extension rectangle's dimensions
ext_length = 0.281257
ext_width = 0.0625
ext_height = main_height  # same thickness

# Step 3 & 4: Calculate position for extension rectangle
# The main rectangle is centered at (0,0), so its right edge is at x = +main_length/2
# The extension's left edge should touch main's right edge: x = main_length/2 + ext_length/2
# The bottom edge of the extension should be at main's center_y (which is 0), so
# ext's center_y = 0 + ext_width/2
ext_center_x = main_length/2 + ext_length/2
ext_center_y = 0 + ext_width/2

# Step 5: Both at base z=0
# So both objects are at z=0

# Create the extension rectangle
extension = (
    cq.Workplane("XY")
    .center(ext_center_x, ext_center_y)
    .box(ext_length, ext_width, ext_height, combine=True)
)

# Combine both solids
result = main_plate.union(extension)

# Export the result
result.val().exportStl("Const.stl")