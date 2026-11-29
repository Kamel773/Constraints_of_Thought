# Import the necessary library
from cadquery import cq

# Create a sketch of an isosceles trapezium
trapezium_sketch = cq.Sketch()
trapezium_sketch.segment((0, -0.15), (0.3, -0.15))  # Base of the trapezium
trapezium_sketch.segment((0.3, -0.15), (0.3, 0.0625))  # Right side of the trapezium
trapezium_sketch.segment((0.3, 0.0625), (0, 0.0625))  # Top of the trapezium
trapezium_sketch.segment((0, 0.0625), (0, -0.15))  # Left side of the trapezium

# Close the sketch to create a face
try:
    trapezium_sketch.close()
except Exception as e:
    print(f'Error closing sketch: {e}')

# Extrude the trapezium sketch to form the 3D trapezoidal prism
trapezoidal_prism = cq.Workplane().placeSketch(trapezium_sketch).extrude(0.75)

# Position the trapezoidal prism to ensure its longest edge is aligned with the primary axis of the coordinate system
trapezoidal_prism = trapezoidal_prism.translate((0, 0, -0.375))

# Verify the dimensions and orientation of the trapezoidal prism
print(trapezoidal_prism.val().BoundingBox())

# Export the trapezoidal prism as an STL file
trapezoidal_prism.val().exportStl("MCTS.stl")