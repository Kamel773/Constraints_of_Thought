import cadquery as cq

# Main rectangle dimensions
length = 0.982759
width = 0.124138
height = 0.827586
cut_length = 0.444828

# Create the main rectangle sketch
sketch = (
    cq.Sketch()
    .rect(length, width)
    # Cut out bottom left corner
    .vertices(((-length/2, -width/2),))
    .rect(cut_length, width, mode='s')
    # Cut out bottom right corner
    .vertices(((length/2, -width/2),))
    .rect(cut_length, width, mode='s')
)

# Extrude the sketch
result = (
    cq.Workplane("XY")
    .placeSketch(sketch)
    .extrude(height)
)

# Center the object in X and Z, and translate in Z
# After extrusion, the base is at z=0; to center, move by -height/2
# To center in X, move by 0 (already centered)
# To center in Y, move by 0 (already centered)
# Adjust Z by +0.077586 units
final = result.translate((0, 0, -height/2 + 0.077586))

# Export as STL
final.val().exportStl("ToT.stl")