import cadquery as cq

# Step 1: Create a 2D sketch of a rectangle with length 0.75 units and width 0.4 units
length = 0.75
width = 0.4
height = 0.2375
hole_diameter = 0.11875

rect_sketch = cq.Workplane("XY").rect(length, width)

# Step 2: Extrude the rectangle to the specified height
solid = rect_sketch.extrude(height)

# Step 3: Add a circular hole at the center of the top face
result = solid.faces("+Z").workplane(centerOption="CenterOfBoundBox").hole(hole_diameter)

result.val().exportStl("MCTS_with_CoT.stl")