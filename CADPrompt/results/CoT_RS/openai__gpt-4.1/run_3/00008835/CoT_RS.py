import cadquery as cq

# Step 1: Create a 2D square with side 0.02812 units
square_sketch = cq.Workplane('XY').rect(0.02812, 0.02812)

# Step 2: Extrude the square by 0.75 units
result = square_sketch.extrude(0.75)

# Step 3: Export to STL
result.val().exportStl('CoT_RS.stl')