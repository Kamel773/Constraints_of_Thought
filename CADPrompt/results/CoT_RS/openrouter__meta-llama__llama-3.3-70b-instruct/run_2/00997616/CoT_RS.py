from cadquery import cq

# Create a new CadQuery assembly
plate = cq.Workplane('XY').rect(1.30586, 0.616516)

# Attach an isosceles triangle on top of the rectangle
plate = plate.union(cq.Workplane('XY').moveTo(0, 0).lineTo(1.30586 / 2, 0.63924).lineTo(1.30586, 0).close().extrude(0.616516))

# Cut out small triangles from the bottom-left and bottom-right corners of the rectangle
plate = plate.faces('<Z').fillet(0.01)
plate = plate.vertices().rect(0.019678, 0.101205, forConstruction=True)
plate = plate.faces('<Z').rect(0.019678, 0.101205).cutBlind(-0.023051)

# Extrude the entire sketch upwards by 0.023051 units
plate = plate.extrude(0.023051)

# Rotate the resulting 3D object by -90 degrees around the Z-axis and translate it to position the center at approximately (0.605354, -0.75, 0)
plate = plate.rotate((0, 0, 0), (0, 0, 1), -90).translate((0.605354, -0.75, 0))

# Save the output with.val().exportStl("CoT_RS.stl")
plate.val().exportStl("CoT_RS.stl")