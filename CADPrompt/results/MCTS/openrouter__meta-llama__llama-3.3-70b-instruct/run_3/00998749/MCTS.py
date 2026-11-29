from cadquery import cq

# Step 1: Sketch a rectangle for the base of the box and extrude it to form the base of the box
base = cq.Workplane("XY").rect(0.440093, 0.143395).extrude(0.143395)

# Step 2: On the top surface of the base, sketch the four walls of the box using two concentric rectangles and extrude them upwards
wall = cq.Workplane("XY").rect(0.440093, 0.143395).fillet(0.017381).extrude(0.131228)

# Combine the base and the wall
box = base.union(wall)

# Translate the box to the specified coordinates for final positioning
box = box.translate((0.440093/2 - 0.030417, 0.143395/2 - 0.030417 + 0.001564, 0.143395/2))

# Save the output as an STL file
box.val().exportStl("MCTS.stl")