from cadquery import cq

# Step 1: Sketch a rectangle for the base of the box
base_sketch = cq.Sketch()
base_sketch.rect(0.440093, 0.143395)

# Step 2: Extrude the base sketch to a depth of 0.143395 units to form the base of the box
base = cq.Workplane("XY").placeSketch(base_sketch).extrude(0.143395)

# Step 3: On the top surface of the base, sketch the four walls of the box using two concentric rectangles
wall_sketch = cq.Sketch()
wall_sketch.rect(0.440093, 0.143395).rect(0.382387, 0.085737)

# To fix the ValueError, we need to select the edges to fillet
wall_sketch = wall_sketch.fillet(0.017381, edges=wall_sketch.edges())

# Extrude this sketch upwards by 0.131228 units to create the walls of the open box
walls = base.faces("<Z").workplane().placeSketch(wall_sketch).extrude(0.131228)

# Adjust the final position of the box by translating it to the center with coordinates (length/2 - 0.030417, width/2 - 0.030417 + 0.001564, height/2)
result = walls.translate((0.440093/2 - 0.030417, 0.143395/2 - 0.030417 + 0.001564, 0.143395/2))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")