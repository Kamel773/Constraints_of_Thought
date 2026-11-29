import cadquery as cq

# Main rectangle dimensions
main_length = 1.5
main_width = 0.413793
main_height = 0.031034

# Cutout rectangle dimensions
cutout_length = (main_length - 1.28276) / 2  # Along X
cutout_width = main_width - 0.31034         # Along Y
fillet_radius = 0.025

# Calculate cutout positions: centered on Y, flush to each X edge
cutout_offset_x = (main_length / 2) - (cutout_length / 2)
cutout_offset_y = 0  # Centered on Y

# Create base plate
result = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Function to create a cutout profile with fillets on two corners of the long edge
def cutout_profile():
    wp = cq.Workplane("XY")
    poly = [
        (0, 0),
        (cutout_length, 0),
        (cutout_length, cutout_width),
        (0, cutout_width)
    ]
    p = wp.polyline(poly).close()
    # Extrude to get a solid, then fillet the bottom edges (y=0)
    solid = p.extrude(0.01)  # Extrude a thin solid just for filleting
    # Select the two bottom edges by their Y position
    # *** FIX: Use 'Y == 0' instead of '|Y == 0' (no leading | in CadQuery selectors for this syntax) ***
    filleted = solid.edges('Y == 0').fillet(fillet_radius)
    # Get the top face (original profile) back to use as a 2D sketch
    face = filleted.faces('>Z').workplane()
    return face

# Place first cutout at the left side
left_cutout_center = (-cutout_offset_x, cutout_offset_y)
# Place second cutout at the right side
right_cutout_center = (cutout_offset_x, cutout_offset_y)

for center in [left_cutout_center, right_cutout_center]:
    # Create the 2D profile for the cutout, on the correct position
    cutout = (
        cq.Workplane("XY")
        .center(center[0], center[1])
    )
    cutout_profile_sketch = cutout_profile()
    # Move the workplane to the correct position
    cutout_profile_sketch = cutout_profile_sketch.center(center[0], center[1])
    cutout_solid = cutout_profile_sketch.extrude(-main_height-0.001)
    result = result.cut(cutout_solid)

# Export STL
result.val().exportStl("MCTS.stl")