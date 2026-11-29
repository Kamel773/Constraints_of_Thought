import cadquery as cq

# Step 1: Define plate dimensions
plate_length = 0.03547
plate_width = 1.27689
plate_height = 0.14188

# Step 3: Define rectangular hole dimensions
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585  # Not used for cut depth, holes go through the plate

spacing_between_holes = 0.047292

# Step 4: Calculate hole centers along the y-axis (symmetrical)
hole_center_y_offset = (hole_width / 2) + (spacing_between_holes / 2)
hole_centers_y = [+hole_center_y_offset, -hole_center_y_offset]

# Step 5: Both holes are centered along the x-axis, and cut through the plate
hole_center_x = 0
hole_cut_depth = plate_height

# Create the base plate
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Step 6: Cut the two rectangular holes
for y in hole_centers_y:
    plate = (
        plate.faces(">Z")
        .workplane(centerOption="CenterOfMass")
        .center(hole_center_x, y)
        .rect(hole_length, hole_width)
        .cutBlind(-hole_cut_depth)
    )

# Step 7: Translate the part: centered in x, offset in y by 0.111555, and centered in z
translate_x = 0
translate_y = 0.111555
translate_z = -plate_height / 2
final_part = plate.translate((translate_x, translate_y, translate_z))

# Export the result
final_part.val().exportStl("Const.stl")