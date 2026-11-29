import cadquery as cq
# Dimensions
plate_length = 0.03547
plate_width = 1.27689
plate_height = 0.14188
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585
padding = 0.047292
# Calculate positions for holes (centered along X, symmetric along Y)
holes_total_width = 2 * hole_width + padding
y1 = (plate_width - holes_total_width) / 2 + hole_width / 2
center1 = y1
center2 = y1 + hole_width + padding
hole_centers = [center1, center2]
hole_y_offsets = [-(plate_width/2) + c for c in hole_centers]
# Create base plate
result = cq.Workplane("XY").box(plate_length, plate_width, plate_height)
# Cut holes
for y_off in hole_y_offsets:
    result = (
        result.faces(">Z").workplane(centerOption="CenterOfMass")
        .center(0, y_off)
        .rect(hole_length, hole_width, centered=True)
        .cutBlind(-hole_height)
    )
# Centering operations
# Center in Z-direction: move by -plate_height/2 so bottom at z = -plate_height/2, top at +plate_height/2
# Y offset: move by +0.111555 units
result = result.translate((0, 0.111555, 0))
result.val().exportStl("MCTS_with_Const.stl")