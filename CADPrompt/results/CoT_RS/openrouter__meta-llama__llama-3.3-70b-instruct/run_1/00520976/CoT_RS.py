from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY').rect(0.75, 0.75).extrude(0.25)

# Sketch another square at the top-right corner of the original square with dimensions approximately 0.15 units by 0.15 units
small_square = cq.Workplane('XY').rect(0.15, 0.15).translate((0.75- 0.15, 0.75 - 0.15, 0))

# Negatively extrude this smaller square by0.25units to avoid going out of the main square
small_extruded_square = small_square.extrude(-0.25)

# Subtract the small extruded square from the main square
result = result.cut(small_extruded_square)

# Save the output with .val().exportStl("CoT_RS.stl")
result.val().exportStl("CoT_RS.stl")