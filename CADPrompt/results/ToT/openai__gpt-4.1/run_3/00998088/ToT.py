import cadquery as cq

# Main rectangle dimensions
main_length = 1.5
main_width = 0.413793
main_height = 0.031034

# Cutout rectangle dimensions
cutout_length = (main_length - 1.28276) / 2  # = 0.10862
cutout_width = main_width - 0.31034           # = 0.103453
cutout_height = main_height + 0.001           # Ensure cut completely through
fillet_radius = 0.025

# Locations for cutouts (symmetrically placed along X, aligned to long edges)
x_offset = (main_length/2) - (cutout_length/2)
y_offset = 0  # Centered in Y direction

# Start the main plate
plate = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Function to make a cutout rectangle with two rounded corners

def make_rounded_rect(length, width, fillet_radius):
    # Draw rectangle at origin
    wp = cq.Workplane("XY")
    # Draw rectangle with vertices
    rect = (
        wp.polyline([
            (-length/2, -width/2),
            (length/2, -width/2),
            (length/2, width/2),
            (-length/2, width/2),
            (-length/2, -width/2)
        ])
        .close()
    )
    # Tag vertices so we can fillet only two corners (the two at +X)
    # After extrusion, fillet top two corners
    return rect

# Positions for the two cutouts
cutout_centers = [
    (+x_offset, y_offset),
    (-x_offset, y_offset)
]

for cx, cy in cutout_centers:
    # Make 2D rectangle sketch at the right place
    cut = (
        cq.Workplane("XY")
        .center(cx, cy)
        .polyline([
            (-cutout_length/2, -cutout_width/2),
            (cutout_length/2, -cutout_width/2),
            (cutout_length/2, cutout_width/2),
            (-cutout_length/2, cutout_width/2),
            (-cutout_length/2, -cutout_width/2)
        ])
        .close()
        .extrude(-cutout_height)
    )
    # Fillet only the two corners at +X
    # After extrusion, these are at (cutout_length/2, +/-cutout_width/2, 0)
    cut = (
        cut.edges(
            cq.selectors.NearestToPointSelector((cx+cutout_length/2, cy+cutout_width/2, main_height/2))
        ).fillet(fillet_radius)
        .edges(
            cq.selectors.NearestToPointSelector((cx+cutout_length/2, cy-cutout_width/2, main_height/2))
        ).fillet(fillet_radius)
    )
    # Cut from the main plate
    plate = plate.cut(cut)

# Export as STL
plate.val().exportStl("ToT.stl")