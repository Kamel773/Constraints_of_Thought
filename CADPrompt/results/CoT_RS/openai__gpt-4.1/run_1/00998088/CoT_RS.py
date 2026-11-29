import cadquery as cq

# Main rectangle parameters
length = 1.5
width = 0.413793
height = 0.031034

# Cutout rectangle parameters (calculated)
cutout_length = (length - 1.28276) / 2  # = 0.10862
cutout_width = width - 0.31034          # = 0.103453
fillet_radius = 0.025

# Start by creating the main rectangle plate
plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Cutout Y position: centered along width
cutout_y = 0  # since the plate is symmetric and the cutouts are aligned symmetrically

# X positions: left and right, flush to the ends
cutout_x_offsets = [
    - (length / 2) + (cutout_length / 2),
    (length / 2) - (cutout_length / 2)
]

# Make one cutout sketch with two corners filleted
# Corrected: use a lambda for vertex selection, not a selector string
cutout_sketch = (
    cq.Sketch()
    .rect(cutout_length, cutout_width)
    # Fillet vertices at lowest Y (bottom two corners)
    .vertices(lambda v: abs(v.y - (-cutout_width/2)) < 1e-6).fillet(fillet_radius)
)

# Extrude two cutouts (holes) through the plate
result = plate
for x in cutout_x_offsets:
    result = (
        result.faces("<Z").workplane(centerOption='CenterOfBoundBox')
        .center(x, cutout_y)
        .placeSketch(cutout_sketch)
        .cutBlind(-height)
    )

# Export to STL
result.val().exportStl("CoT_RS.stl")
