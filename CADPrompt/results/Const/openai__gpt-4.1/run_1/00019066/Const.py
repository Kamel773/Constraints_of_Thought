import cadquery as cq

# Step 1: Define dimensions for base rectangle
length = 0.345        # Length of base rectangle (X)
width = 0.0024        # Width of base rectangle (Y)
# Step 3: Set thickness (extrusion in Z)
thickness = 0.001     # Very thin plate

# Step 4 & 5: Define rod dimensions
rod_length = 0.00375  # Rod size along X
rod_width = 0.0075    # Rod size along Y
rod_height = 3 * length  # Rod size along Z, as specified

# Step 2: Create base plate
plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(thickness)
)

# Step 6: Place rod at one corner, standing upwards (+Z)
# Let's use the lower-left corner of the plate (minimum X and Y)
# Plate origin is at (0,0,0), so minimum X = -length/2, minimum Y = -width/2
rod_base_x = -length/2
rod_base_y = -width/2
rod_base_z = thickness  # Start rod just above the plate

rod = (
    cq.Workplane("XY")
    .transformed(offset=(rod_base_x, rod_base_y, thickness))
    .box(rod_length, rod_width, rod_height, centered=(False, False, False))
)

# Step 7: Union rod and plate
final = plate.union(rod)

# Export
final.val().exportStl("Const.stl")