from cadquery import cq

# Create a new CadQuery assembly
assembly = cq.Assembly() if hasattr(cq, 'Assembly') else None

# Check if assembly was created successfully
if assembly is None:
    print("CadQuery Assembly not found. Please update your CadQuery library.")
else:
    # Define the dimensions of the rectangles
    length = 0.0625
    width = 0.75
    height = 0.0034

    # Create the first rectangle (wall)
    wall = cq.Workplane('XY').rect(width, length).extrude(height)

    # Create the second rectangle (floor)
    floor = cq.Workplane('XY').rect(length, width).extrude(height)

    # Position the floor rectangle to connect with the wall rectangle
    floor = floor.translate((0, -width/2 + length/2, 0))

    # Add the wall and floor rectangles to the assembly
    assembly.add(wall)
    assembly.add(floor)

    # Save the assembly to an STL file
    assembly.val().exportStl("CoT_RS.stl")