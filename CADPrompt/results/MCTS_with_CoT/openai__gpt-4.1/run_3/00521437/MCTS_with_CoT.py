import cadquery as cq
# Plate dimensions
length = 0.03547
width = 1.27689
height = 0.14188

# Hole (rectangle) dimensions
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585

# Padding between holes (center-to-center spacing = hole_width + padding)
holes_padding = 0.047292

# Calculate positions for holes (centered in length, symmetric in width)
half_plate_width = width / 2
half_hole_width = hole_width / 2

# The center positions of the holes along Y are:
holes_center_to_center = hole_width + holes_padding
hole1_y = -holes_center_to_center / 2
hole2_y = holes_center_to_center / 2

# The X position is always centered (0)
hole_x = 0

# Create the base plate
plate = cq.Workplane('XY').rect(length, width).extrude(height)

# Create the two holes sketches on the top face
holes = (
    plate.faces('>Z').workplane()
    .center(hole_x, hole1_y).rect(hole_length, hole_width)
    .center(0, holes_center_to_center).rect(hole_length, hole_width)
    .cutBlind(-hole_height)
)

# Final translation: offset in y-direction by 0.111555, center in z by shifting by -height/2
final = holes.translate((0, 0.111555, -height/2))

final.val().exportStl("MCTS_with_CoT.stl")