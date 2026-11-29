from cadquery import cq

# Step 1: Create a sketch of an irregular rhombus
points = [(-0.215997, -071707), (0.283196/2 - 0.086266, -0.571139/2+ 0.128415), (0.283196/2 + 0.154673, 0.571139/2- 0.103869), (0.283196/3 - 0.094331, 0.571139-0.45031)]
sketch = cq.Sketch()
for i in range(len(points)):
    if i == 0:
        sketch = sketch.vertex(points[i][0], points[i][1])
    else:
        sketch = sketch.line(points[i][0], points[i][1])
# Close the sketch
sketch = sketch.close()

# Step 2: Extrude the sketch to form the main body of the excavator
height = 0.493701
body = sketch.extrude(height)

# Step 3: Create a rectangular prism
width = 0.1323
length = 0.78659
height_prism = 0.203642
prism = cq.Workplane('XY').rect(width, length).extrude(height_prism)

# Step 4: Rotate the rectangular prism around the Z-axis
angle = -41.7
prism = prism.rotate((0, 0, 1), (0, 0, 0), angle)

# Step 5: Translate the rectangular prism to the specified position
x =0.223543
y = -0.361526
z = 0.301748
prism = prism.translate((x, y, z))

# Step 6: Attach the rectangular prism to the center of one of the extruded edges on the rhombus
# Since we can't directly access the edges of the body, we will attach the prism to the center of the body
body = body.union(prism)

# Export the result
result = body.val()
result.exportStl("Const.stl")