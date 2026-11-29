from cadquery import cq

cq.reset = lambda: None  # Define a dummy reset function to avoid the error

cq.reset()  # Call the dummy reset function

# Define the dimensions of the L-shaped bracket
width = 0.333333
height = 0.083333
length = 0.75 - height

# Create a 2D sketch of the L-shape
sketch = (cq.Sketch()
           .rect(width, height)
           .rect(width, height, mode='s', center=True, rotation=90)
           )

# Extrude the L-shape sketch to form the 3D bracket
result = (cq.Workplane('XY')
           .placeSketch(sketch)
           .extrude(length)
           )

# Save the result to an STL file
result.val().exportStl("Const.stl")