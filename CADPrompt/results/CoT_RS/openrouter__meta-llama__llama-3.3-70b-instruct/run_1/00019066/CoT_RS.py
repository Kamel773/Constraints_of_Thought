from cadquery import Assembly, Workplane

# Create a new CadQuery assembly
assembly = Assembly()

# Define the dimensions of the rectangle
length = 0.345
width = 0.0024

# Create the rectangle
rect = Workplane('XY').rect(length, width).extrude(0.001)

# Define the dimensions of the rod
rod_length = 0.00375
rod_width = 0.75
rod_height = 3 * length

# Create the rod
rod = Workplane('XY').rect(rod_length, rod_width).extrude(rod_height)

# Position the rod at one corner of the rectangle
rod = rod.translate((0, 0, 0.001))

# Add the rectangle and rod to the assembly
assembly.add(rect)
assembly.add(rod)

# Save the assembly to an STL file
assembly.val().exportStl("CoT_RS.stl")