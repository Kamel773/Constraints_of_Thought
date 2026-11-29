from cadquery import cq

# Step 1: Create a sketch for the horizontal section of the L shape
horizontal_section = cq.Sketch()
horizontal_section.segment((0, 0), (0.024896, 0))

# Step 2: Draw a spline curve for the vertical section of the L shape
vertical_section = cq.Sketch()
vertical_section.spline([(0.024896, 0), (0.024896, 0.752339)])

# Step 3: Extend the vertical section with a straight line
vertical_section.segment((0.024896, 0.752339), (0, 0.752339))

# Step 4: Combine the horizontal and vertical sections
L_shape_sketch = horizontal_section.union(vertical_section)

# Step 5: Extrude the L shape sketch to a specified depth
result = cq.Workplane('XY').placeSketch(L_shape_sketch).extrude(0.018672)

# Export the result as an STL file
result.val().exportStl("Const.stl")