from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.42 units and a width of 0.75 units.
rect = cq.Workplane("XY").rect(0.42, 0.75)

# Step 2: Extrude the sketched rectangle by 0.015 units to create a three-dimensional shape.
extruded_rect = rect.extrude(0.015)

# Step 3: Position the extruded rectangle to be centered at the origin for further processing or assembly.
# Since we are working with CadQuery, the positioning is implicit in the workplane and rectangle creation.
# Thus, we directly proceed to export the result as an STL file.
result = extruded_rect
result.val().exportStl("MCTS.stl")