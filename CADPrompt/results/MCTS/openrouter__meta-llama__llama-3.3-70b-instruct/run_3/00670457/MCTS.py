# Import the necessary library
from cadquery import cq

# Step 1: Sketch a long rectangle with a length of 0.051687 units and a width of 0.120604 units.
rect_sketch = cq.Sketch()
rect_sketch.rect(0.051687, 0.120604)

# Step 2: Sketch an isosceles trapezium with a base length of 0.051687 units and attach it to the shorter edge of the previously sketched rectangle.
trapezium_sketch = cq.Sketch()
trapezium_sketch.trapezoid(0.051687, 0.100000, 0.050000)

# To combine the two sketches, we need to union them
combined_sketch = rect_sketch.union(trapezium_sketch)

# Step 3: Extrude the combined shape of the rectangle and trapezium to a height of 0.75 units to form the 3D object.
result = cq.Workplane("XY").placeSketch(combined_sketch).extrude(0.75)
result.val().exportStl("MCTS.stl")