import cadquery as cq

# Dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

# Main rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Corner positions (relative to center)
x_half = length / 2
y_half = width / 2
cutout_half = cutout_size / 2

corner_centers = [
    ( x_half - cutout_half,  y_half - cutout_half),
    (-x_half + cutout_half,  y_half - cutout_half),
    ( x_half - cutout_half, -y_half + cutout_half),
    (-x_half + cutout_half, -y_half + cutout_half)
]

for (x, y) in corner_centers:
    result = (
        result.faces("+Z")
        .workplane(centerOption="CenterOfMass")
        .transformed(offset=(x, y, 0))
        .rect(cutout_size, cutout_size)
        .cutBlind(-height)
    )

result.val().exportStl("MCTS_with_CoT.stl")