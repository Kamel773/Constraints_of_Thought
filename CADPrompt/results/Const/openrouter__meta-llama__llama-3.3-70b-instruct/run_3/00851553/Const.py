from cadquery import cq

# Step 1: Create an extruded rectangle for the upper part of the workbench.
workbench = cq.Workplane("XY").rect(1.05974, 0.362338).extrude(0.362338)

# Step 2: Hollow the inside of the rectangle by cutting out a smaller rectangle.
inner_rect = cq.Workplane("XY").rect(0.954546, 0.261039).extrude(0.314632)
workbench = workbench.cut(inner_rect)

# Step 3: Create legs for the workbench.
leg = cq.Workplane("XY").rect(0.041039, 0.136796).extrude(0.314632)

# Step 4: Position the legs at the bottom of the workbench, centered and perpendicular to the upper surface.
workbench = workbench.faces("<Z").fillet(0.01)
leg1 = leg.translate((0.5 * (1.05974 - 0.041039), 0, -0.362338 - 0.314632))
leg2 = leg.translate((0.5 * (1.05974 - 0.041039) - 1.05974, 0, -0.362338 - 0.314632))
workbench = workbench.union(leg1).union(leg2)

# Step 5: Add a rod connecting the bottom of the left and right leg.
rod = cq.Workplane("XY").circle(0.054261).extrude(1.05974 - 0.041039)
rod = rod.translate((0, 0, -0.362338 - 0.314632 + 0.01))
workbench = workbench.union(rod)

# Export the result
result = workbench.val()
result.exportStl("Const.stl")