import cadquery as cq

# Dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Coordinates for the centers of each cutout (since cutouts are flush at corners)
cutout_offsets = [
    (-length/2 + cutout_size/2, -width/2 + cutout_size/2),  # Bottom Left
    ( length/2 - cutout_size/2, -width/2 + cutout_size/2),  # Bottom Right
    (-length/2 + cutout_size/2,  width/2 - cutout_size/2),  # Top Left
    ( length/2 - cutout_size/2,  width/2 - cutout_size/2)   # Top Right
]

# Make square cutouts at each corner, cut through the full height
for x, y in cutout_offsets:
    result = (
        result.faces("+Z")
        .workplane(centerOption="CenterOfMass")
        .center(x, y)
        .rect(cutout_size, cutout_size)
        .cutBlind(-height)
    )

result.val().exportStl("MCTS_with_CoT.stl")