from cadquery import cq

cq = cq.Workplane('XY')

# Create a new CadQuery assembly
assembly = cq

# Create a sketch of an irregular rhombus
sketch = (cq.Sketch()
       .vertex((0, 0))
       .lineTo(-0.215997, -0.071707)
       .lineTo(0.283196/2 - 0.086266, -0.571139/2 + 0.128415)
       .lineTo(0.283196/2 + 0.154673, 0.571139/2 - 0.103869)
       .lineTo(0.283196/3 - 0.094331, 0.571139 - 0.45031)
       .lineTo(-0.215997, -0.071707)
       .close()
       )

# Extrude the sketch to form the main body of the excavator
body = sketch.extrude(0.49371)

# Create a rectangular prism
prism = cq.Workplane('XY').rect(0.1323, 0.78659).extrude(0.203642)

# Rotate the prism and translate it to the specified position
prism = prism.rotate((0,0,1), -41.7).translate((0.223543,0.361526, 0.301748))

# Attach the prism to the center of one of the extruded edges on the rhombus
result = body.union(prism)

# Save the result to an STL file
result.val().exportStl("CoT.stl")