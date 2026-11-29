from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1.05974 units and a width of 0.362338 units to form the base of the workbench.
workbench_base = cq.Workplane("XY").rect(1.05974, 0.362338)

# Step 2: Extrude the sketched rectangle to a depth of 0.362338 units to form the upper part of the workbench
workbench = workbench_base.extrude(0.362338)

# Step 2 (continued): Cut out a smaller rectangle from the center with dimensions 0.954546 units in length, 0.261039 units in width, and 0.314632 units in depth to make it hollow
hollow_workbench = workbench.faces("+Z").fillet(0.01).faces("-Z").rect(0.954546, 0.261039).extrude(-0.314632)

# Step 3: Create the legs by extruding rectangles with dimensions 0.041039 units in length and 0.136796 units in width to a height of 0.314632 units
leg = cq.Workplane("XY").rect(0.041039, 0.136796).extrude(0.314632)

# Position the legs centered and perpendicular to the bottom of the workbench surface
leg1 = workbench.faces("-Z").workplane().moveTo(-0.5*1.05974 + 0.5*0.041039, -0.5*0.362338 + 0.5*0.136796).union(leg)
leg2 = workbench.faces("-Z").workplane().moveTo(0.5*1.05974 - 0.5*0.041039, -0.5*0.362338 + 0.5*0.136796).union(leg)

# Add a rod connecting the bottom of the left and right leg
rod = cq.Workplane("XY").circle(0.054261).extrude(1.05974 - 0.041039)
rod = workbench.faces("-Z").workplane().moveTo(-0.5*1.05974 + 0.5*0.041039 + 0.041039/2, -0.5*0.362338 + 0.5*0.136796).union(rod)

# Combine all the parts into a single workbench
workbench = hollow_workbench.union(leg1).union(leg2).union(rod)

# Export the workbench as an STL file
workbench.val().exportStl("MCTS.stl")