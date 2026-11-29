from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.75 units and a width of 0.375 units.
rect = cq.Workplane("XY").rect(0.75, 0.375)

# Step 2: Extrude the sketched rectangle to a height of 0.015611 units.
rect_extruded = rect.extrude(0.015611)

# Step 3 & 4: Cut a circular hole with a diameter of 0.09375 units at the top right corner of the extruded rectangle,
#           positioned 0.015625 units from both the right and top edges.
hole_diameter = 0.09375
hole_radius = hole_diameter / 2
padding = 0.015625
hole = (
    cq.Workplane("XY")
    .moveTo(0.75 - padding - hole_radius, 0.375 - padding - hole_radius)
    .circle(hole_radius)
    .extrude(-0.015611)  # Extrude downwards to cut the hole
)
result = rect_extruded.cut(hole)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")