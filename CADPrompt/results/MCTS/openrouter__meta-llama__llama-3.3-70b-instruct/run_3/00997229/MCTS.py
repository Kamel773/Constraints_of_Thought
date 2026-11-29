from cadquery import cq

# Create a sketch of a long rectangle with a length of 0.848067 units and a width of 0.197368 units
rect_sketch = cq.Sketch()
rect_sketch.rect(0.848067, 0.197368)

# Create the rectangle
rect = rect_sketch.rect(0.848067, 0.197368).finalize()

# Replace the ends of the rectangle with two circles
small_circle_sketch = cq.Sketch()
small_circle_sketch.circle(0.157782 / 2)
small_circle = small_circle_sketch.finalize()

large_circle_sketch = cq.Sketch()
large_circle_sketch.circle(0.196626 / 2)
large_circle = large_circle_sketch.finalize()

# Combine the circles into a single sketch
sketch = small_circle.union(large_circle)

# Extrude the sketch to form the basic shape of the wrench
wrench = rect.extrude(0.1)

# Create two circular holes within the two circular ends of the wrench
small_hole = wrench.faces('>Z').workplane().circle(0.094737 / 2).cutThruAll()
large_hole = wrench.faces('<Z').workplane().circle(0.094737 / 2).cutThruAll()

# Combine the wrench and holes into a single object
result = small_hole.union(large_hole)

# Export the result as an STL file
result.val().exportStl('MCTS.stl')