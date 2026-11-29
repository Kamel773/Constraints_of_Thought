from cadquery import cq

# Step 1: Sketch the pentagon-like shape
pentagon = cq.Workplane("XY").polyline(
    [(0, 0), (0.725228, 0), (0.932436, 0.725228/4 + 0.0155), 
     (1.05676, 0.725228/2), (0.932436, 0.725228 - (0.725228/4 + 0.0155)), 
     (0.725228, 0.725228), (0, 0.725228), (0, 0)]
).close()

# Step 2: Extrude the sketched pentagon-like shape
taxis = (0, 0, 1)  # Define the axis for extrusion (in this case, the Z-axis)
height = 0.103604  # Define the height for extrusion
result = pentagon.extrude(dir=cq.Vector(*taxis), distance=height)

# Step 3: Translate and rotate the extruded 3D object
translated_result = result.translate((0, 0, 0))  # Translation vector (no translation in this case)
rotated_result = translated_result.rotate((0, 0, 0), (0, 0, 1), 0)  # Rotation vector (no rotation in this case)

# Export the result to an STL file
rotated_result.val().exportStl("MCTS.stl")