import cadquery as cq

# Dimensions
total_length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(height)
)

# Calculate positions for the corner cutouts
half_length = total_length / 2.0
half_width = width / 2.0
half_cutout = cutout_size / 2.0

# Corner centers (relative to center, at top face)
cutout_centers = [
    (half_length - half_cutout,  half_width - half_cutout),  # top right
    (-(half_length - half_cutout),  half_width - half_cutout),  # top left
    (half_length - half_cutout, -(half_width - half_cutout)),  # bottom right
    (-(half_length - half_cutout), -(half_width - half_cutout)),  # bottom left
]

# Cut the four corner squares
for (x, y) in cutout_centers:
    result = (
        result.faces(">Z").workplane(centerOption="CenterOfMass")
        .transformed(offset=(x, y, 0))
        .rect(cutout_size, cutout_size)
        .cutBlind(-height)
    )

# Export to STL
result.val().exportStl("MCTS.stl")