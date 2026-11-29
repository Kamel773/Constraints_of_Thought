import cadquery as cq

# Step 1: Create the main rectangle sketch
length = 0.982759
width = 0.124138
cut_length = 0.444828

# Start with the main rectangle
sketch = (
    cq.Sketch()
    .rect(length, width)
)

# Step 2: Cut out two rectangles from the bottom corners
# The rectangles to remove have the same width as the main rectangle, and length = 0.444828
# We place these at the bottom left and bottom right corners

# Calculate positions for the corners
half_length = length / 2
half_cut = cut_length / 2

# In CadQuery, use .rect(..., mode='s', center=(...)) to create cutouts
# 'position' is not a valid keyword; the correct keyword is 'center'
# Bottom left cut-out
sketch = (
    sketch
    .rect(cut_length, width, mode='s', center=(-(half_length - half_cut), -width/2))
)
# Bottom right cut-out
sketch = (
    sketch
    .rect(cut_length, width, mode='s', center=((half_length - half_cut), -width/2))
)

# Step 3: Extrude the resulting sketch
extrude_height = 0.827586
solid = (
    cq.Workplane("XY")
    .placeSketch(sketch)
    .extrude(extrude_height)
)

# Step 4: Translate to center with respect to width and adjust height
# Adjust Z by 0.077586 units
final_obj = solid.translate((0, 0, 0.077586))

# Export STL
final_obj.val().exportStl("CoT.stl")
