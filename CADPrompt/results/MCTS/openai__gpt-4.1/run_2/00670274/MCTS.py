import cadquery as cq

# Main rectangle parameters
length = 0.333015
width = 0.908225
height = 0.006055

# Cutout (square) parameters
cutout_size = 0.090822

# Create the main rectangle block
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate positions for the four corner cutouts
corner_offsets = [
    (( length/2 - cutout_size/2),  ( width/2 - cutout_size/2)),  # Top Right
    (-(length/2 - cutout_size/2),  ( width/2 - cutout_size/2)),  # Top Left
    (-(length/2 - cutout_size/2), -(width/2 - cutout_size/2)),  # Bottom Left
    (( length/2 - cutout_size/2), -(width/2 - cutout_size/2)),  # Bottom Right
]

# Cut the square cutouts from each corner on the top face
def cut_corner_squares(obj):
    for (x, y) in corner_offsets:
        obj = (
            obj.faces('>Z')
            .workplane(centerOption='CenterOfMass')
            .center(x, y)
            .rect(cutout_size, cutout_size)
            .cutBlind(-height)
        )
    return obj

result = cut_corner_squares(result)

# Export to STL
result.val().exportStl("MCTS.stl")