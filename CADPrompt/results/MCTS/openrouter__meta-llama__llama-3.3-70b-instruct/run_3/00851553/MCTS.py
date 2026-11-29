from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1.05974 units and a width of 0.362338 units to form the base of the workbench.
workbench_base = cq.Workplane("XY").rect(1.05974, 0.362338)

# Step 2: Extrude the sketched rectangle to a depth of 0.362338 units to form the upper part of the workbench.
workbench_upper = workbench_base.extrude(0.362338)

# Step 3: Cut out a smaller rectangle from the center of the extruded upper part, with dimensions 0.954546 units in length, 0.261039 units in width, and a depth of 0.314632 units to create a hollow interior.
hollow_interior = workbench_upper.faces("+Z").workplane().rect(0.954546, 0.261039).cutBlind(-0.314632)

# Add legs to the left and right side of this object.
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632
leg = cq.Workplane("XY").rect(leg_length, leg_width).extrude(leg_height)
workbench_with_legs = hollow_interior.faces("-Z").workplane().moveTo(-0.5 * (1.05974 - leg_length), -0.5 * (0.362338 - leg_width)).union(leg).moveTo(0.5 * (1.05974 - leg_length), -0.5 * (0.362338 - leg_width)).union(leg)

# Add a rod connecting the bottom of the left and right leg.
rod_diameter = 0.108522
rod_length = 1.05974 - 2 * 0.041039
rod = cq.Workplane("XY").circle(rod_diameter / 2).extrude(rod_length)
workbench_with_rod = workbench_with_legs.faces("-Z").workplane().moveTo(-0.5 * rod_length, -0.5 * (0.362338 - rod_diameter)).union(rod)

# Save the output as an STL file
workbench_with_rod.val().exportStl("MCTS.stl")