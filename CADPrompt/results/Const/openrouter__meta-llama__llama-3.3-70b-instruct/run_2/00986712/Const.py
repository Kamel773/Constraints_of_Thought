from cadquery import cq

# Step 1: Create a rectangular sketch with specified dimensions.
length = 0.875
width = 0.15
sketch = cq.Sketch()
sketch.rect(length, width)

# Step 2: Round two corners of the same long edge of the rectangle.
fillet_radius = 0.025
rounded_corners = 2
vertices = list(sketch.vertices())
vertices.sort(key=lambda v: v.x)
sketch = sketch.fillet(fillet_radius, entities=vertices[0:2])

# Step 3: Extrude the sketch to a specified height.
height = 1.5
result = sketch.extrude(height)

# Step 4: Create two small, evenly-spaced circular holes on the same side as the rounded corners.
hole_diameter = 0.3
num_holes = 2
spacing = 'even'
padding_length = -0.639071
padding_height = -0.639071
hole_spacing = (length + padding_length) / (num_holes + 1)
for i in range(num_holes):
    hole_x = hole_spacing * (i + 1)
    hole_y = padding_height
    result = result.faces('<Z').hole(hole_diameter / 2, hole_x, hole_y)

# Save the result as an STL file
result.val().exportStl("Const.stl")