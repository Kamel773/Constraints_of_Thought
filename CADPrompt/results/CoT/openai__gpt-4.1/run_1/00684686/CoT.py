import cadquery as cq

# Step 1: Plate dimensions
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255

# Step 2: Hole dimensions (approx 1/4th of plate)
hole_length = 0.12897
hole_height = 0.479215
# (as per description, this is the vertical height of the hole through the plate)

# Step 3: Hole position
bottom_clearance = 0.005463
# The hole is centered horizontally, and offset from the bottom by bottom_clearance

# Create base plate
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Calculate center of hole in X and Y
offset_x = 0  # Centered along X
# Along Y: the plate's bottom is at y = -plate_width/2
hole_center_y = -plate_width/2 + bottom_clearance + hole_height/2

# Create the cut (through all the plate)
result = (
    plate.faces(">Z")
    .workplane(origin=(0, hole_center_y, plate_height))
    .rect(hole_length, hole_height)
    .cutBlind(-plate_height)
)

# Final translation
translated = result.translate((-0.050509, -0.014477, 0.286873))

# Export as STL
translated.val().exportStl("CoT.stl")
