import cadquery as cq

# Dimensions for the base plate
length = 0.03547
width = 1.27689
height = 0.14188

# Dimensions for the holes
hole_length = 0.03547
hole_width = 0.5677508
hole_depth = 0.094585

# Padding between the holes (edge to edge)
hole_padding = 0.047292

# Translation offset in y-direction
y_offset = 0.111555

# Calculate the y-center positions of the two holes:
# The holes are symmetric about the center, separated by the padding.
hole_centers_y = []
total_holes_width = 2 * hole_width + hole_padding
# The center of the two holes are at +/- (hole_width/2 + hole_padding/2)
hole_y_offset = (hole_width + hole_padding) / 2
hole_centers_y = [hole_y_offset, -hole_y_offset]

# Ensure that holes do not touch edges: check min distance to plate edge
min_edge_distance = (width - (2 * hole_width + hole_padding)) / 2
if min_edge_distance <= 0:
    raise ValueError("Holes touch or exceed plate edge: check dimensions.")

# Create the base plate centered at (0, 0, 0)
plate = cq.Workplane("XY").box(length, width, height)

# Cut two symmetric holes
hole_wplane = plate.faces("+Z").workplane(centerOption="CenterOfBoundBox")
for y in hole_centers_y:
    hole_wplane = hole_wplane.center(0, y).rect(hole_length, hole_width, centered=True).center(0, -y)

# Now cut the two rectangles (the workplane is positioned back after each hole)
plate = hole_wplane.cutBlind(-hole_depth)

# Translate: center in x and z, apply y offset
result = plate.translate((0, y_offset, -height / 2))

result.val().exportStl("MCTS_with_Const.stl")
