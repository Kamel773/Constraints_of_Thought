import cadquery as cq

# Dimensions
plate_length = 0.03547
plate_width = 1.27689
plate_height = 0.14188

hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585

padding = 0.047292

def center_offset(total, part, padding=0):
    return (total - 2*part - padding) / 2

# Create the base plate, centered at (0,0,0)
plate = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Calculate y positions for the holes (symmetric along y)
y_hole_offset = (hole_width / 2) + (padding / 2)

# x positions are centered, since hole_length == plate_length
x_hole = 0

# z position: the holes are on top face (z = plate_height)

# Create the two holes
holes = (
    cq.Workplane("XY")
    .center(x_hole, y_hole_offset)
    .rect(hole_length, hole_width)
    .extrude(-hole_height)
    .union(
        cq.Workplane("XY").center(x_hole, -y_hole_offset).rect(hole_length, hole_width).extrude(-hole_height)
    )
)

# Cut holes from the base plate
part = plate.cut(holes)

# Translate the part:
# Centered in X, offset +0.111555 in Y, centered in Z based on plate_height
final = part.translate((0, 0.111555, -plate_height/2))

# Export
final.val().exportStl("ToT.stl")