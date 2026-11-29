import cadquery as cq

# Dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

# Create the main rectangle (box)
main_box = cq.Workplane("XY").box(length, width, height)

# Calculate the positions for the cutouts (centered at corners)
half_length = length / 2.0
half_width = width / 2.0
half_cutout = cutout_size / 2.0

# Define corner positions for cutout centers
cutout_centers = [
    ( half_length - half_cutout,  half_width - half_cutout), # top-right
    (-half_length + half_cutout,  half_width - half_cutout), # top-left
    (-half_length + half_cutout, -half_width + half_cutout), # bottom-left
    ( half_length - half_cutout, -half_width + half_cutout), # bottom-right
]

# Cut the squares at corners
result = main_box
for (x, y) in cutout_centers:
    result = result.faces('>Z').workplane(centerOption='ProjectedOrigin').transformed(offset=(x, y, 0)).rect(cutout_size, cutout_size).cutBlind(-height)

# Export to STL
result.val().exportStl("ToT.stl")