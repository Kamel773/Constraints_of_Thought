from cadquery import cq

# Create a new CadQuery assembly
plate = cq.Workplane('XY').moveTo(0.009237, 0.722001).lineTo(0.309261 + 0.009237, 0).lineTo(-0.309261 + 0.009237, 0).lineTo(-0.140078 + 0.009237, 0.722001).close()

# Extrude the sketch to create the 3D plate
plate = plate.extrude(0.011084)

# Translate the extruded shape slightly to the left by 0.018474 units to center it properly
plate = plate.translate(((-0.018474), 0, 0))

# Save the output with .val().exportStl("CoT.stl")
plate.val().exportStl("CoT.stl")