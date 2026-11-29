import cadquery as cq

# Dimensions
length = 0.982759
width = 0.124138
extrusion_height = 0.827586
cutout_length = 0.444828
cutout_width = width  # same as main rectangle
z_shift = 0.077586

# Step 1: Create main rectangle base as a 2D sketch
base = (
    cq.Workplane("XY")
    .rect(length, width)
)

# Step 2: Sketch cutout rectangle at bottom left corner
cutout1_center_x = -length / 2 + cutout_length / 2
# Step 3: Sketch cutout rectangle at bottom right corner
cutout2_center_x = length / 2 - cutout_length / 2

# Use a single 2D sketch for all cutouts, then extrude and cut
# Create the main profile and subtract both cutouts as 'holes'
sketch = (
    cq.Workplane("XY")
    .rect(length, width)
    .pushPoints([
        (cutout1_center_x, 0),
        (cutout2_center_x, 0)
    ])
    .rect(cutout_length, cutout_width)
)

# Step 4: Extrude the 2D sketch
solid = sketch.extrude(extrusion_height)

# Step 5: Move the solid along Z by z_shift
final_object = solid.translate((0, 0, z_shift))

# Export to STL
final_object.val().exportStl("Const.stl")