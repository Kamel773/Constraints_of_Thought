from cadquery import cq

# Create a new CADQuery assembly
body = cq.Workplane()
# Define the points for the irregular rhombus
points = [(-0.215997, -0.071707), (0.283196/2 - 0.086266, -0.571139/2 + 0.128415), (0.283196/2 + 0.154673, 0.571139/2 - 0.103869), (0.283196/3 - 0.094331, 0.571139 - 0.45031)]
# Create a sketch of the irregular rhombus
sketch = cq.Sketch()
for i in range(len(points)):
    if i == 0:
        sketch = sketch.moveTo(points[i][0], points[i][1])
    else:
        sketch = sketch.lineTo(points[i][0], points[i][1])
    if i == len(points) - 1:
        sketch = sketch.close()
# Extrude the sketch to form the main body of the excavator
body = sketch.extrude(0.493701)
# Create a rectangular prism
prism = cq.Workplane().rect(0.1323, 0.78659).extrude(0.203642)
# Rotate the prism by -41.7 degrees around the Z-axis
prism = prism.rotate((0, 0, -41.7))
# Translate the prism to the position (0.223543, -0.361526, 0.301748)
prism = prism.translate((0.223543, -0.361526, 0.301748))
# Combine the body and the prism
result = body.union(prism)
# Export the result to an STL file
result.val().exportStl("ToT.stl")