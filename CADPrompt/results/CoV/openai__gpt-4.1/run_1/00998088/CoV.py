import cadquery as cq

# Parameters
length = 1.5
width = 0.413793
height = 0.031034
cutout_length = (length - 1.28276) / 2
cutout_width = width - 0.31034
fillet_radius = 0.025
cutout_offset_x = (length / 2) - (cutout_length / 2)
cutout_center_y = 0

# The cutout_length and cutout_width must be positive and big enough to fillet.
# Let's check values and adjust slightly if needed
# (Also, fillet radius must be smaller than half cutout_width and half cutout_length.)

min_dim = min(cutout_length, cutout_width)
if fillet_radius * 2 >= min_dim:
    fillet_radius = (min_dim / 2) - 1e-3  # Leave a small margin
    if fillet_radius < 0:
        fillet_radius = 0  # No fillet possible, but avoid negative

# Main plate
plate = cq.Workplane('XY').rect(length, width).extrude(height)

# Cutout 1 (left slot)
cutout1 = (
    cq.Workplane('XY')
    .center(-cutout_offset_x, cutout_center_y)
    .rect(cutout_length, cutout_width)
    .extrude(height + 0.01)
)
if fillet_radius > 0 and cutout_length > 0 and cutout_width > 0:
    # Only apply fillet if there's enough size
    # Use selection for all side edges, not just '|Y' (which might not work well depending on orientation)
    cutout1 = cutout1.edges('>Z and (|Y or |X)').fillet(fillet_radius)

# Cutout 2 (right slot)
cutout2 = (
    cq.Workplane('XY')
    .center(cutout_offset_x, cutout_center_y)
    .rect(cutout_length, cutout_width)
    .extrude(height + 0.01)
)
if fillet_radius > 0 and cutout_length > 0 and cutout_width > 0:
    cutout2 = cutout2.edges('>Z and (|Y or |X)').fillet(fillet_radius)

# Subtract cutouts from plate
result = plate.cut(cutout1).cut(cutout2)

# Export STL
result.val().exportStl('CoV.stl')