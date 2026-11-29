from cadquery import cq

# Create a new CadQuery assembly
# assembly = cq.Assembly()  # This line has been commented out as it's not being used

# Define the points for the irregular rhombus sketch
points = [(-0.215997, -0.071707), (0.283196/2 - 0.086266, -0.571139/2 + 0.128415), (0.283196/2 + 0.154673, 0.571139/2 - 0.103869), (0.283196/3 - 0.094331, 0.571139 - 0.45031)]

# Create the sketch of the irregular rhombus
sketch = cq.Sketch('XY').push(points).finalize()

# Extrude the sketch by a height of 0.493701 to form the main body of the excavator
body = sketch.extrude(0.493701)

# Create a rectangular prism with dimensions 0.1323 by 0.78659 by 0.203642
prism = cq.Workplane('XY').rect(0.1323, 0.78659).extrude(0.203642)

# Rotate the prism by -41.7 degrees around the Z-axis
prism = prism.rotate((0, 0, -41.7))

# Translate the prism to the position (0.223543, -0.361526, 0.301748)
prism = prism.translate((0.223543, -0.361526, 0.301748))

# Attach the prism to the center of one of the extruded edges on the rhombus
comp = cq.Compound.makeCompound([body.val(), prism.val()])

# Save the output as an STL file
comp.val().exportStl("CoT.stl")