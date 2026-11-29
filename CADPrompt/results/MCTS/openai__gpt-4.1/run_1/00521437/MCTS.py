import cadquery as cq

# Base rectangle dimensions
length = 0.03547        # X direction
width = 1.27689         # Y direction
height = 0.14188        # Z direction (extrude)

# Hole rectangle dimensions
hole_length = 0.03547   # X direction (same as plate length)
hole_width = 0.5677508  # Y direction
hole_height = 0.094585  # Z direction (extrude cut)

# Padding between holes (Y direction)
hole_spacing = 0.047292

# Y offset for centering final part
final_y_offset = 0.111555

# Calculate Y positions of hole centers
# The two hole centers are symmetric along Y, spaced apart by hole_spacing
usable_width = width - hole_width * 2 - hole_spacing
# To keep holes away from edges, determine their Y center positions
y1 = -(hole_width/2 + hole_spacing/2)
y2 = +(hole_width/2 + hole_spacing/2)
# But since the holes should be symmetric about Y=0, and not touch edges:
hole_y_centers = [y1, y2]

# Start the model
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Cut the two holes in the top face
# We'll position them on the top face, centered in X, and at y1 and y2
hole_positions = [
    (0, y1),
    (0, y2)
]

work = result.faces("<Z")  # Select top face
for pos in hole_positions:
    work = work.workplane(centerOption="CenterOfMass").center(pos[0], pos[1]) \
        .rect(hole_length, hole_width) \
        .cutBlind(-hole_height)

result = work

# Center the part in Z and apply y offset
offset_z = -height/2  # Center in Z
offset_y = final_y_offset
result = result.translate((0, offset_y, offset_z))

# Export to STL
result.val().exportStl("MCTS.stl")