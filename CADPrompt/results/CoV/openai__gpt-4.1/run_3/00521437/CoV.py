import cadquery as cq

plate_length = 0.03547
plate_width = 1.27689
plate_height = 0.14188
hole_length = 0.03547
hole_width = 0.5677508
hole_depth = 0.094585
padding = 0.047292
y_offset = 0.111555

# Build the plate
result = cq.Workplane('XY').box(plate_length, plate_width, plate_height, centered=(True, True, True))

# Calculate hole centers
hole_y_center = (hole_width + padding) / 2
hole_positions = [hole_y_center, -hole_y_center]

# Cut holes
for y in hole_positions:
    result = result.faces('>Z').workplane().center(0, y).rect(hole_length, hole_width, centered=(True, True)).cutBlind(-hole_depth)

# Translate the part
result = result.translate((0, y_offset, 0))

# Export to STL
result.val().exportStl('CoV.stl')