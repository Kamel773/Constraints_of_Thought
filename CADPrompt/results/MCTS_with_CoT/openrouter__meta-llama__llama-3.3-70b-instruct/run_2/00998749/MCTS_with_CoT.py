import cadquery as cq
# Step 1: Sketch a rectangle for the base of the box
base_sketch = cq.Workplane("XY").rect(0.440093, 0.143395)
# Step 2: Extrude the base sketch to a depth of 0.143395 units to form the base of the box
base_solid = base_sketch.extrude(0.143395)
# Step 3: Sketch the four walls of the box using two concentric rectangles on the top surface of the base
wall_sketch = (
    cq.Workplane("XY")
   .rect(0.440093, 0.143395)
   .rect(0.382387, 0.721321)
)
# Step 4: Create the wall solid by extruding the wall sketch upwards by 0.131228 units
wall_solid = wall_sketch.extrude(0.131228)
# Add a small rounded edge or chamfer to the inside corners of the wall with a radius of 0.017381 units
wall_solid = wall_solid.edges().fillet(0.017381)
# Combine the base and wall solids
result = base_solid.union(wall_solid)
# Adjust the final position of the box by translating it to the center with coordinates (length/2 - 0.030417, width/2 - 0.030417 + 0.001564, height/2)
result = result.translate((0.220093 - 0.030417, 0.0716975 - 0.030417 + 0.001564, 0.0716975))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")