import cadquery as cq

# Define parameters
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

# Start by creating the main rectangle and extruding it
main = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# The offset from center to the corner cutout centers
x_offset = (length / 2) - (cutout_size / 2)
y_offset = (width / 2) - (cutout_size / 2)

# Positions for the four cutouts (corner centers)
cutout_centers = [
    ( x_offset,  y_offset),  # Top right
    (-x_offset,  y_offset),  # Top left
    ( x_offset, -y_offset),  # Bottom right
    (-x_offset, -y_offset),  # Bottom left
]

# Create the four square cutouts at corners on the top face
def cutout(obj):
    return (
        obj.faces("+Z")
        .workplane(centerOption='CenterOfMass')
        .pushPoints(cutout_centers)
        .rect(cutout_size, cutout_size)
        .cutBlind(-height)
    )

result = cutout(main)

# Export the result as STL
result.val().exportStl("MCTS.stl")