from cadquery import cq

# Step 1: Create an extruded rectangle for the upper part of the workbench.
workbench_length = 1.05974
workbench_width = 0.362338
workbench_depth = 0.362338
workbench = cq.Workplane("XY").rect(workbench_length, workbench_width).extrude(workbench_depth)

# Step 2: Hollow out the inside of the rectangle.
inner_length = 0.954546
inner_width = 0.261039
inner_depth = 0.314632
inner_rect = cq.Workplane("XY").rect(inner_length, inner_width).extrude(inner_depth)
workbench = workbench.cut(inner_rect)

# Step 3: Create a leg for the left side of the workbench.
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632
left_leg = cq.Workplane("XY").rect(leg_length, leg_width).extrude(leg_height)
left_leg = left_leg.translate((-(workbench_length - leg_length) / 2, -workbench_width / 2, -leg_height))
workbench = workbench.union(left_leg)

# Step 4: Create a leg for the right side of the workbench.
right_leg = cq.Workplane("XY").rect(leg_length, leg_width).extrude(leg_height)
right_leg = right_leg.translate(((workbench_length - leg_length) / 2, -workbench_width / 2, -leg_height))
workbench = workbench.union(right_leg)

# Step 5: Add a rod connecting the bottom of the left and right leg.
rod_diameter = 0.108522
rod_length = workbench_length - leg_length
rod = cq.Workplane("XY").circle(rod_diameter / 2).extrude(rod_length)
rod = rod.translate((0, -workbench_width / 2 - rod_diameter / 2, -leg_height))
workbench = workbench.union(rod)

# Export the result as an STL file
workbench.val().exportStl("Const.stl")