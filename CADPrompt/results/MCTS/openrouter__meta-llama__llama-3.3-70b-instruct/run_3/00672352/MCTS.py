from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.75 units and a width of 0.375 units.
rect = cq.Workplane("XY").rect(0.75, 0.375)

# Step 2: Extrude the sketched rectangle to a height of 0.015611 units.
extruded_rect = rect.extrude(0.015611)

# Step 3: Create a circular hole with a diameter of 0.09375 units at the top right corner of the extruded rectangle, offset by 0.015625 units from both the right and top edges.
hole_diameter = 0.09375
hole_radius = hole_diameter / 2
hole_padding = 0.015625
hole = cq.Workplane("XY").circle(hole_radius).extrude(0.015611)
positioned_hole = hole.translate((0.75 - hole_padding - hole_radius, 0.375 - hole_padding - hole_radius, 0))
result = extruded_rect.cut(positioned_hole)

# Export the result as an STL file
result.val().exportStl("MCTS.stl")