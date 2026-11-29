import cadquery as cq

# Dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

# Build base rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Define positions for the four corner cutouts (relative to the rectangle center)
off_x = (length / 2) - (cutout_size / 2)
off_y = (width / 2) - (cutout_size / 2)
cutout_centers = [
    ( off_x,  off_y),  # Top right
    (-off_x,  off_y),  # Top left
    (-off_x, -off_y),  # Bottom left
    ( off_x, -off_y)   # Bottom right
]

# Cut the four square cutouts
for cx, cy in cutout_centers:
    result = (
        result.faces(">Z")
        .workplane(centerOption="CenterOfMass")
        .center(cx, cy)
        .rect(cutout_size, cutout_size)
        .cutBlind(-height)
    )

result.val().exportStl("MCTS_with_CoT.stl")