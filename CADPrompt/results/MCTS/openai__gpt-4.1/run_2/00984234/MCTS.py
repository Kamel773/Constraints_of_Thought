import cadquery as cq

# Main rectangle dimensions
main_length = 0.982759
main_width = 0.124138
main_height = 0.827586

# Cutout rectangle dimensions (same width as main rectangle)
cutout_length = 0.444828
cutout_width = main_width

# Start a 2D sketch for the main rectangle, centered at origin
sketch = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
)

# Cutout: bottom left
cutout1_center_x = - (main_length/2) + (cutout_length/2)
cutout1_center_y = 0  # since cutout is full width, only need to center in y
sketch = sketch.moveTo(cutout1_center_x, cutout1_center_y).rect(cutout_length, cutout_width)

# Cutout: bottom right
cutout2_center_x = (main_length/2) - (cutout_length/2)
cutout2_center_y = 0
sketch = sketch.moveTo(cutout2_center_x, cutout2_center_y).rect(cutout_length, cutout_width)

# Extrude the 2D sketch with cutouts
main_solid = sketch.extrude(main_height)

# Center the object with respect to its width (already centered in XY),
# and adjust its height by translating it +0.077586 in Z.
main_solid = main_solid.translate((0, 0, 0.077586))

# Export to STL
main_solid.val().exportStl("MCTS.stl")