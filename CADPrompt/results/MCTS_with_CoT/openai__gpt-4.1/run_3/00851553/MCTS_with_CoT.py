import cadquery as cq
# Main workbench top
length = 1.05974
width = 0.362338
depth = width
hollow_length = 0.954546
hollow_width = 0.261039
hollow_depth = 0.314632
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632
rod_diameter = 0.108522
# 1. Create workbench top
bench = cq.Workplane('XY').rect(length, width).extrude(depth)
# 2. Hollow out the top
bench = bench.faces('>Z').workplane(centerOption='CenterOfMass').rect(hollow_length, hollow_width).cutBlind(-hollow_depth)
# 3. Add left leg
leg_y = 0  # centered along Y
leg_x = -0.5 * (length - leg_length)
leg_z = -0.5 * depth - 0.5 * leg_height
left_leg = cq.Workplane('XY').center(leg_x, leg_y).rect(leg_length, leg_width).extrude(leg_height).translate((0,0,leg_z + 0.5 * leg_height))
# 4. Add right leg
right_leg_x = 0.5 * (length - leg_length)
right_leg = cq.Workplane('XY').center(right_leg_x, leg_y).rect(leg_length, leg_width).extrude(leg_height).translate((0,0,leg_z + 0.5 * leg_height))
# 5. Add connecting rod
rod_length = abs(right_leg_x - leg_x)
rod_z = leg_z - 0.5 * leg_height + 0.5 * rod_diameter
rod = cq.Workplane('XY').center(0,0).circle(0.5 * rod_diameter).extrude(rod_length)
rod = rod.rotate((0,0,0),(0,1,0),90)
rod = rod.translate(((leg_x + right_leg_x)/2, 0, rod_z))
# Combine all parts
result = bench.union(left_leg).union(right_leg).union(rod)
result.val().exportStl("MCTS_with_CoT.stl")