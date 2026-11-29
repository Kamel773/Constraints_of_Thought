from cadquery import cq

cq.Assembly = cq.Compound
# Create a new CadQuery assembly
result = cq.Compound.makeCompound([])
# Create the first rectangle
rect1 = cq.Workplane('XY').rect(0.75, 0.75).extrude(0.00195)
# Add the first rectangle to the assembly
result = result.combine(rect1)
# Create the second rectangle
rect2 = cq.Workplane('XY').rect(0.281257, 0.0625).extrude(0.00195)
# Position the second rectangle to connect to the right edge of the first rectangle, starting halfway up its height
rect2 = rect2.translate((0.75, 0, 0.00195/2))
# Add the second rectangle to the assembly
result = result.combine(rect2)
# Save the result to an STL file
result.val().exportStl("CoT.stl")