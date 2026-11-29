from cadquery import Assembly, Workplane, cq

# Create a new CadQuery assembly
assembly = Assembly()

# Create a sketch of an irregular rhombus
rhombus_sketch = Workplane().moveTo(-0.215997,-71.707).lineTo(0.283196/2 - 0.086266, -0.571139/2 + 0.128415)
rhombus_sketch = rhombus_sketch.lineTo(0.283196/2 + 0.154673, 0.571139/2 - 0.103869)
rhombus_sketch = rhombus_sketch.lineTo(0.283196/3 - 0.094331, 0.571139 - 0.45031)
rhombus_sketch = rhombus_sketch.lineTo(-0.215997,0.071707)
rhombus_sketch = rhombus_sketch.close()

# Extrude the sketch by a height of 0.493701 to form the main body of the excavator
excavator_body = rhombus_sketch.extrude(0.49371)

# Create a rectangular prism with dimensions 0.1323 by 0.78659 by 0.203642
prism = Workplane().rect(0.1323, 0.78659).extrude(0.203642)

# Rotate the prism by -41.7 degrees around the Z-axis
rotated_prism = prism.rotate((0, 0, 1), (0, 0, 0), (0, 0, 0), -41.7)

# Translate the prism to the position (0.223543,0.361526, 0.301748)
translated_prism = rotated_prism.translate((0.223543,0.361526, 0.301748))

# Attach the prism to the center of one of the extruded edges on the rhombus
assembly.add(excavator_body)
assembly.add(translated_prism.locate((0, 0, 0)))

# Save the output with .val().exportStl("CoT_RS.stl")
result = assembly.val()
result.exportStl("CoT_RS.stl")