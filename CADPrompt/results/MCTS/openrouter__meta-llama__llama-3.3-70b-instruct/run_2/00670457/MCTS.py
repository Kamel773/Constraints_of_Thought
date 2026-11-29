# Import the necessary modules
from cadquery import cq

# Create a sketch of a long rectangle with a length of 0.051687 units and a width of 0.120604 units.
rect_sketch = cq.Sketch()
rect_sketch.rect(0.051687,0.12064)

# Create a sketch of an isosceles trapezium with a base length of0.051687units
trap_sketch = cq.Sketch()
trap_sketch.segment((0, 0), (0.051687, 0))
trap_sketch.segment((0.051687, 0), (0.0308435, 0))
trap_sketch.segment((0.0308435, 0), (0.0308435, 0.05))
trap_sketch.segment((0.0308435, 0.05), (0, 0))

# Create a workplane to combine the sketches
workplane = cq.Workplane('XY')

# Add the rectangle sketch to the workplane
rect = workplane.placeSketch(rect_sketch).extrude(0.75)

# Add the trapezium sketch to the workplane at a different location
trap = (workplane
    .placeSketch(trap_sketch)
    .translate(cq.Vector(-0.035, -0.060304, 0))
    .extrude(0.75)
)

# Combine the two shapes using the union method
result = rect.union(trap)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")