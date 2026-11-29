from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.75 units and a width of 0.75 units to form the base of the L shaped object.
base_sketch = cq.Sketch()
base_sketch.rect(0.75, 0.75)

# Step 2: Sketch a rectangle with a length of 0.75 units and a width of 0.1875 units at one end of the base sketch to form the vertical part of the L shaped object.
vertical_sketch = cq.Sketch()
vertical_sketch.rect(0.75, 0.1875)

# Combine the base and vertical sketches
base_wp = cq.Workplane("XY").placeSketch(base_sketch)
vertical_wp = cq.Workplane("XY").placeSketch(vertical_sketch).translate((0, 0.75 - 0.1875))

combined_sketch = base_wp.union(vertical_wp)

# Step 3: Extrude the combined sketch of the base and vertical parts to a height of 0.1875 units to create the L shaped object.
result = combined_sketch.extrude(0.1875)

# Step 4: Position the L shaped object in the desired location and orientation within the CAD environment.
# For simplicity, we will place it at the origin (0, 0, 0)
result = result.translate((0, 0, 0))

# Export the result as an STL file
result.val().exportStl("MCTS.stl")