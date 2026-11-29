from cadquery import cq

# Create a square sketch with specified dimensions
square_length = 0.86802
square_width = 0.86802
square_sketch = cq.Sketch()
square_sketch.rect(square_length, square_width)

# Attach a semi-circle to the top of the square sketch
semi_circle_diameter = 0.8682
semi_circle_radius = semi_circle_diameter / 2
semi_circle_sketch = cq.Sketch()
semi_circle_sketch.arc((0, semi_circle_radius), semi_circle_radius, 0, 180)

# Combine the sketches
combined_sketch = square_sketch.combine(semi_circle_sketch)

# Extrude the combined sketch to the specified height
height = 0.152284
result = combined_sketch.extrude(height)

# Export the result as an STL file
result.val().exportStl("Const.stl")