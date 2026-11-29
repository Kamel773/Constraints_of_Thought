import cadquery as cq

# Main rectangle dimensions
main_length = 1.5
main_width = 0.413793
main_height = 0.031034

# Cutout rectangle dimensions
cutout_length = (main_length - 1.28276) / 2  # ~0.10862
cutout_width = main_width - 0.31034          # ~0.103453
fillet_radius = 0.025

# Start by creating the main plate
plate = (
    cq.Workplane('XY')
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Calculate Y position for cutouts (centered on width)
y_pos = 0

# Calculate X positions for cutouts (symmetrical, aligned with main rectangle's edges)
x_offset = (main_length / 2) - (cutout_length / 2)

# Function to create a single cutout solid with fillet on two corners on one long edge
def make_cutout():
    # Draw rectangle at (0, 0)
    wp = cq.Workplane('XY')
    # Make rectangle
    cutout_profile = (
        wp.rect(cutout_length, cutout_width)
        .extrude(main_height * 2) # Make solid first
    )
    # Fillet only the two top edge vertices (those furthest in +Y) by first selecting the two edges along the top
    # Get the face in +Y direction, then select only the two horizontal edges (in X direction)
    # These are the two edges along the top side
    cutout_profile = cutout_profile.faces('>Y').edges('|X').fillet(fillet_radius)
    return cutout_profile

# Make left and right cutouts (aligned to the edges, positioned in X; Z needs to intersect plate)
left_cutout = make_cutout().translate((-x_offset, y_pos, 0))
right_cutout = make_cutout().translate((x_offset, y_pos, 0))

# Apply cutouts to the main plate
result = plate.cut(left_cutout).cut(right_cutout)

# Export the result
result.val().exportStl("CoT_RS.stl")
