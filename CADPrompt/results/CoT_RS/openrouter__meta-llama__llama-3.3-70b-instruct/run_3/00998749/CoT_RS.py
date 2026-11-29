from cadquery import cq

# Define the dimensions
width = 0.440093
height = 0.143395
depth = 0.143395
inner_width = 0.382387
inner_length = 0.721321
radius = 0.017381
wall_height = 0.131228
length = 0.721321
x_translation = length/2 - 0.030417
y_translation = width/2 - 0.030417 + 0.001564
z_translation = height/2

# Create the base
base = cq.Workplane("XY").rect(width, height).extrude(depth)

# Create the wall sketch
wall_sketch = (cq.Workplane("XY")
               .rect(width, length)
               .cut(cq.Workplane("XY").rect(inner_width, inner_length).fillet(radius)))

# Extrude the wall sketch
wall_sketch = wall_sketch.extrude(wall_height)

# Combine the base and the wall
result = base.union(wall_sketch)

# Translate the result to the center
result = result.translate((x_translation, y_translation, z_translation))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")