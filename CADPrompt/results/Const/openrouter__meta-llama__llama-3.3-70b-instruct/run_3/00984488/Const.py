from cadquery import cq

# Step 1: Create a square sketch with specified dimensions.
length = 0.86802
width = 0.86802
square_sketch = (cq.Sketch()
    .segment((0, 0), (length, 0))
    .segment((length, 0), (length, width))
    .segment((length, width), (0, width))
    .segment((0, width), (0, 0))
)

# Step 2: Attach a semi-circle to the top of the square sketch.
diameter = 0.86802
radius = diameter / 2
semi_circle_sketch = (cq.Sketch()
    .arc((length / 2, width), radius, (0,1), (1, 0))
)

# Combine the square and semi-circle sketches
combined_sketch = square_sketch.combine(semi_circle_sketch)

# Step 3: Extrude the combined sketch to form the 3D object.
height = 0.152284
result = cq.Workplane('XY').placeSketch(combined_sketch).extrude(height)

# Export the result as an STL file
result.val().exportStl("Const.stl")