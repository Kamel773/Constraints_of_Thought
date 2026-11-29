import cadquery as cq

# Step 1: Define plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Step 2: Define hole diameter
hole_diameter = 0.301003

# Step 3: Hole positions
# All holes are aligned along the length (X), near the top left corner
hole_spacing = hole_diameter + 0.050167
hole1_center_x = 0.446488
hole1_center_y = height - 0.050167  # Top edge offset

hole2_center_x = hole1_center_x + hole_spacing
hole2_center_y = hole1_center_y

hole3_center_x = hole2_center_x + hole_spacing
hole3_center_y = hole1_center_y

# Step 4: Create the base plate
plate = (
    cq.Workplane("XY")
    .box(length, width, height, centered=[False, True, False])
)

# Step 5: Cut the holes
for center_x, center_y in [
    (hole1_center_x, hole1_center_y),
    (hole2_center_x, hole2_center_y),
    (hole3_center_x, hole3_center_y)
]:
    # Move to the top face ("+Z")
    plate = (
        plate.faces(">Z").workplane(origin=(center_x, 0, height))
        .hole(hole_diameter, depth=width)
    )

# Step 6: Rotate 180 degrees about Z axis
done = plate.rotate((0, 0, 0), (0, 0, 1), 180)

done.val().exportStl("Const.stl")