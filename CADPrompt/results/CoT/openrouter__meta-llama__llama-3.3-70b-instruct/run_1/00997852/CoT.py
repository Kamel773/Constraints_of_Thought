from cadquery import Assembly, Workplane

# Create a new CadQuery assembly
result = Assembly()

# Create the base rectangle
base = Workplane('XY').rect(1.5, 0.153061).extrude(0.918367)

# Add the base to the assembly
result = result.add(base)

# Create the smaller rectangle on top of the base
smaller_rect = Workplane('XY').rect(1.43878 / 2, 0.841837 / 2).center(0, 0).extrude(0.229592)

# Translate the smaller rectangle to be centered on the base
smaller_rect = smaller_rect.translate((0, 0, 0.918367))

# Add the smaller rectangle to the assembly
result = result.add(smaller_rect)

# Save the result as an STL file
result.exportStl("CoT.stl")