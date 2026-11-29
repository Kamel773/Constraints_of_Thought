import cadquery as cq

# Step 1: Define main plate dimensions
plate_length = 0.03547
plate_width = 1.27689
plate_height = 0.14188

# Step 3: Define hole dimensions
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585  # Depth to cut (extrude negatively)

# Step 5: Spacing between the two holes
hole_spacing = 0.047292

# Step 2: Create base plate
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Step 6: Compute positions of holes (centered along length, symmetric along width)
holes_y_total = hole_width * 2 + hole_spacing
assert holes_y_total < plate_width, "Holes and spacing must fit within the plate width."

# Y positions of the two holes (centered)
hole1_y = - (hole_spacing + hole_width) / 2
hole2_y = + (hole_spacing + hole_width) / 2

# Both holes are centered along x (length)
hole_x = 0

# Step 4: Cut the holes (extrude negatively fully through the plate)
hole_depth = -plate_height  # Ensures full cut through the plate

result = (
    plate
    .faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .center(hole_x, hole1_y)
    .rect(hole_length, hole_width)
    .cutBlind(hole_depth)
    .center(0, hole2_y - hole1_y)  # Move from hole1 to hole2
    .rect(hole_length, hole_width)
    .cutBlind(hole_depth)
)

# Step 7: Center in z and offset in y
offset_y = 0.111555
center_z = -plate_height / 2  # Center base at z=0
result = result.translate((0, offset_y, center_z))

# Export as STL
result.val().exportStl("Const.stl")