import cadquery as cq

# Step 1: Define base plate dimensions
length = 0.03547
width = 1.27689
height = 0.14188

# Step 3: Define cutout (hole) rectangle dimensions
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585

distance_between_holes = 0.047292

# Step 4: Calculate y-offset for holes
hole_y_offset = (width - 2*hole_width - distance_between_holes)/2

# Step 5: First hole center
center_x1 = length/2
center_y1 = hole_y_offset + hole_width/2
# Step 6: Second hole center (symmetric)
center_x2 = length/2
center_y2 = width - hole_y_offset - hole_width/2

# Step 2: Create base plate
plate = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Step 7: Cut out the two rectangular holes
# Position holes at correct locations
holes = (
    cq.Workplane('XY')
    .center(center_x1 - length/2, center_y1 - width/2)
    .rect(hole_length, hole_width)
    .extrude(-hole_height)
    .center(center_x2 - center_x1, center_y2 - center_y1)
    .rect(hole_length, hole_width)
    .extrude(-hole_height)
)

# Subtract holes from plate
plate = plate.cut(holes)

# Step 8: Translate part so it is centered in x and z, and offset in y
final_part = plate.translate((-length/2, -width/2 + 0.111555, -height/2))

# Export STL
final_part.val().exportStl("Const.stl")