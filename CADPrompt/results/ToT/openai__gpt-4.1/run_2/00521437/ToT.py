import cadquery as cq

# Main rectangle dimensions
length = 0.03547
width = 1.27689
height = 0.14188

# Hole rectangle dimensions
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585

# Padding between holes
padding = 0.047292

# Calculate position of holes: holes are symmetric and centered in Y, spaced by padding
holes_total_width = 2 * hole_width + padding
center_to_hole_center = (hole_width + padding / 2)

# Check: holes do not touch each other or edges
side_clearance = (width - holes_total_width) / 2
assert side_clearance > 0, "Holes touch the edge!"

# Create base plate
part = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Positions of the holes (Y direction, symmetric about center)
hole_y_offset = (padding + hole_width) / 2
hole_positions = [hole_y_offset, -hole_y_offset]

# Cut holes
for y in hole_positions:
    part = part.faces(">Z").workplane(centerOption='CenterOfMass').center(0, y).rect(hole_length, hole_width, centered=True).cutBlind(-hole_height)

# Translate to center in Z and with 0.111555 offset in Y
y_offset = 0.111555
z_offset = -height/2
part = part.translate((0, y_offset, z_offset))

# Export STL
part.val().exportStl("ToT.stl")