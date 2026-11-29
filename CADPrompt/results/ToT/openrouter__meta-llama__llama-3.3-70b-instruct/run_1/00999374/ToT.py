from cadquery import cq

# Create a new CADQuery assembly
assembly = cq.Assembly()

# Define the points for the irregular rhombus sketch
points = [(-0.215997, -0.071707), (0.283196/2 - 0.086266, -0.571139/2 + 0.128415), (0.283196/2 + 0.154673, 0.571139/2 - 0.103869), (0.283196/3 - 0.094331, 0.571139 - 0.45031)]

# Create the sketch of the irregular rhombus
sketch = cq.Sketch()
for i, point in enumerate(points):
    if i == 0:
        sketch = sketch.move(point[0], point[1])
    else:
        sketch = sketch.line(point[0], point[1])
    if i == len(points) - 1:
        sketch = sketch.close()

# Extrude the sketch to form the main body of the excavator
body = sketch.extrude(0.493701)

# Create a rectangular prism
prism = cq.Workplane().rect(0.1323, 0.78659).extrude(0.203642)

# Rotate the prism by -41.7 degrees around the Z-axis
prism = prism.rotate((0, 0, 1), (0, 0, 0), -41.7)

# Translate the prism to the specified position
prism = prism.translate((0.223543, -0.361526, 0.301748))

# Attach the prism to the center of one of the extruded edges on the rhombus
result = body.union(prism)

# Export the result as an STL file
result.val().exportStl("ToT.stl")