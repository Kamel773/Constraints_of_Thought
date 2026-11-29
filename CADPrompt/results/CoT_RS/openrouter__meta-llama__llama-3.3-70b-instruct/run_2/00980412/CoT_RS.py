from cadquery import cq


# Create a new CadQuery assembly
assembly = cq.Assembly()

# Define the base and height of the triangle
base_length = 0.037173
height = 0.759401

# Define the thickness of the extrusion
thickness = 0.015931

# Create a new sketch
sketch = cq.Sketch()

# Draw the triangle
sketch.segment((0, 0), (base_length, 0))
sketch.segment((base_length, 0), (0, height))
sketch.segment((0, height), (0, 0))

# Create a CadQuery workplane from the sketch
wp = cq.Workplane('XY').placeSketch(sketch)

# Hollow out the triangle by creating a smaller triangle inside
inner_sketch = cq.Sketch()
inner_sketch.segment((0.001, 0.001), (base_length - 0.002, 0.001))
inner_sketch.segment((base_length - 0.002, 0.001), (0.001, height - 0.002))
inner_sketch.segment((0.001, height - 0.002), (0.001, 0.001))
inner_wp = cq.Workplane('XY').placeSketch(inner_sketch)

# Extrude the outer and inner triangles
outer_extrude = wp.extrude(thickness)
inner_extrude = inner_wp.extrude(thickness)

# Subtract the inner triangle from the outer triangle to create the hollow effect
result = outer_extrude.cut(inner_extrude)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")