import cadquery as cq

# Step 1: Sketch a circle with a radius of 0.75 units on the XY plane
circle_sketch = cq.Workplane("XY").circle(0.75)

# Step 2: Extrude the circle sketch by 0.20923 units along the Z-axis
cylinder = circle_sketch.extrude(0.20923)

# Step 3: The extrusion is along the positive Z, so the base is on the XY plane by default

# Export the result as STL
cylinder.val().exportStl("MCTS.stl")