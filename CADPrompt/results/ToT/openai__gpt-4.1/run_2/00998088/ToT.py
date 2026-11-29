import cadquery as cq

# Main rectangle dimensions
length = 1.5
width = 0.413793
height = 0.031034

# Cutout rectangle dimensions
cutout_length = (length - 1.28276) / 2
cutout_width = width - 0.31034
fillet_radius = 0.025

# Create main plate
plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate cutout positions (centered along length, at both sides)
y_pos = 0  # centered along Y
x_offset = (length/2) - (cutout_length/2)

# Function to create a cutout rectangle with fillets at two long-edge corners

def cutout_sketch():
    # Start at lower left
    sk = (
        cq.Sketch()
        .rect(cutout_length, cutout_width)
    )
    # Fillet two corners at one long edge (say, the lower left and lower right corners)
    # Rectangle points: (LL, LR, UR, UL) in counter-clockwise order
    sk = sk.vertices([0, 1]).fillet(fillet_radius)
    return sk

# Cutout 1: left side
plate = (
    plate.faces('>Z').workplane(centerOption='CenterOfMass')
    .center(-x_offset, 0)
    .placeSketch(cutout_sketch())
    .cutBlind(-height)
)
# Cutout 2: right side
plate = (
    plate.faces('>Z').workplane(centerOption='CenterOfMass')
    .center(x_offset, 0)
    .placeSketch(cutout_sketch())
    .cutBlind(-height)
)

# Export STL
plate.val().exportStl("ToT.stl")