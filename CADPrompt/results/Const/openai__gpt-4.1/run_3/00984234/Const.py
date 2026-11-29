import cadquery as cq

# Step 1: Define main rectangle dimensions
main_length = 0.982759
main_width = 0.124138

# Step 2: Define cutout rectangles dimensions
cutout_length = 0.444828
cutout_width = main_width  # Same as main rectangle width

# Step 5: Extrusion height
extrude_height = 0.827586
# Step 6: Translation height offset
z_offset = 0.077586

# Create the main rectangle sketch centered at (0,0)
sketch = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
)

# Step 2: Bottom left cutout rectangle (aligned bottom left)
# The main rectangle spans from (-main_length/2, -main_width/2) to (main_length/2, main_width/2)
# The bottom left cutout will be at the bottom left corner, so its center is located at:
# x = -main_length/2 + cutout_length/2
# y = 0 (since cutout covers the full width)
sketch = (
    sketch
    .rect(cutout_length, cutout_width, centered=False)
    .moveTo(-main_length/2, -main_width/2)
)

# Step 3: Bottom right cutout rectangle (aligned bottom right)
# Its lower left corner is at (main_length/2 - cutout_length, -main_width/2)
sketch = (
    sketch
    .rect(cutout_length, cutout_width, centered=False)
    .moveTo(main_length/2 - cutout_length, -main_width/2)
)

# Step 4: Subtract the two cutouts from the main rectangle
# We use .cutBlind(0) to just create the profile, but here, since we're using sketches, we can use .cut() with the right logic, but it's easier to use .rect() with negative wires.
profile = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .rect(cutout_length, cutout_width, centered=False).moveTo(-main_length/2, -main_width/2)
    .rect(cutout_length, cutout_width, centered=False).moveTo(main_length/2 - cutout_length, -main_width/2)
)

# Step 5: Extrude to given height
solid = profile.extrude(extrude_height)

# Step 6: Center along width (already centered along width and length because of initial positioning)
# Apply translation along Z by z_offset
result = solid.translate((0, 0, z_offset))

# Export to STL
result.val().exportStl("Const.stl")