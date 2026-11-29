from cadquery import cq

dimensions = {
    'horizontal_length': 0.024896,
    'vertical_length': 0.752339,
    'deep': 0.018672
}

# Create a 2D sketch of the L-shaped object
sketch = cq.Sketch()

# Add a short horizontal line to the sketch
sketch = sketch.segment((0, 0), (dimensions['horizontal_length'], 0))

# Add a straight line to the sketch
sketch = sketch.segment((dimensions['horizontal_length'], 0), (dimensions['horizontal_length'], dimensions['vertical_length']))

# Create a workplane to extrude the sketch
workplane = cq.Workplane('XY').moveTo(0, 0).hLine(dimensions['horizontal_length']).vLine(dimensions['vertical_length'])

# Extrude the L-shaped sketch to a depth to create the 3D object
result = workplane.extrude(dimensions['deep'])

# Save the result as an STL file
result.val().exportStl("MCTS.stl")