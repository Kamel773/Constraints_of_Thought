from cadquery import cq

# Step 1: Create a workplane and sketch a rectangle for the base of the box
base = cq.Workplane('XY').rect(0.440093, 0.143395).extrude(0.143395)

# Step 2: On the top surface of the base, sketch two concentric rectangles for the walls of the box
wall_sketch = cq.Workplane('XY').rect(0.382387, 0.721321)
wall = wall_sketch.fillet(0.017381).extrude(0.131228)

# Combine the base and wall to form the open box
box = base.union(wall)

# Adjust the final position of the box by translating it to the center
box = box.translate((0.440093/2 - 0.030417, 0.143395/2 - 0.030417 + 0.001564, 0.143395/2))

# Save the output as an STL file
box.val().exportStl("MCTS.stl")