from cadquery import cq

# Define the points for the irregular rhombus
points = [(-0.215997, -71707), (0.283196/2 - 0.086266, -0.571139/2+ 0.128415), (0.283196/2 + 0.154673, 0.571139/2- 0.103869), (0.283196/3 - 0.094331, 0.571139 - 0.45031)]

# Create a sketch of the irregular rhombus
sketch = cq.Sketch('XY')
for i in range(len(points)):
    if i == 0:
        sketch = sketch.vertex(*points[i])
    else:
        sketch = sketch.vertex(*points[i]).line()

# Close the sketch
sketch = sketch.close()

# Extrude the sketch to form the main body of the excavator
body = sketch.extrude(0.49371)

# Create a rectangular prism
prism = cq.Workplane('XY').rect(0.1323, 0.78659).extrude(0.203642)

# Rotate the prism around the Z-axis
prism = prism.rotate((0, 0, -41.7))

# Translate the prism to the specified position
prism = prism.translate((0.223543,0.361526, 0.301748))

# Attach the prism to the center of one of the extruded edges on the rhombus
result = body.union(prism)

# Save the result as an STL file
result.val().exportStl('CoT_RS.stl')