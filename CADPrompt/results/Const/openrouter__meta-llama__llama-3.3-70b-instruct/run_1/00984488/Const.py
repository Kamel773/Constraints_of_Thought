from cadquery import cq

# Step 1: Create a square sketch with specified dimensions
square_length = 0.86802
square_width = 0.86802
square_sketch = cq.Sketch()
square_sketch = square_sketch.rect(square_length, square_width)

# Step 2: Attach a semi-circle to the top of the square sketch
semi_circle_diameter = 0.86802
semi_circle_radius = semi_circle_diameter / 2
semi_circle_sketch = cq.Sketch()
ssemi_circle_sketch = semi_circle_sketch.arc((0, square_width / 2), semi_circle_radius, 0, 180)

# Combine the square and semi-circle sketches
combined_sketch = square_sketch.combine(semi_circle_sketch)

# Step 3: Extrude the combined sketch to the specified height
extrusion_height = 0.152284
result = combined_sketch.extrude(extrusion_height)

# Export the result to an STL file
result.val().exportStl("Const.stl")