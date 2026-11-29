from cadquery import cq

# Create a rectangle in the X-Y plane with dimensions 1.05 units in length and 0.375 units in width.
rect = cq.Workplane("XY").rect(1.05, 0.375)

# Extrude the created rectangle along the Z-axis to a height of 0.9 units.
main_rect = rect.extrude(0.9)

# Create two sketches of smaller rectangles with dimensions 0.6 units in length and 0.15 units in width and attach them to the left and right sides of the initial rectangle.
left_sketch = cq.Workplane("XY").rect(0.6, 0.15).translate((-(1.05/2 - 0.6/2), 0))
right_sketch = cq.Workplane("XY").rect(0.6, 0.15).translate(((1.05/2 - 0.6/2), 0))

# Extrude both smaller rectangles to the same height of 0.9 units, but in the opposite direction such that they protrude outwards from the main rectangle.
left_protrusion = left_sketch.extrude(-0.9)
right_protrusion = right_sketch.extrude(-0.9)

# Combine all features into a single object
result = main_rect.union(left_protrusion).union(right_protrusion)

# Export the result as an STL file
result.val().exportStl("MCTS.stl")