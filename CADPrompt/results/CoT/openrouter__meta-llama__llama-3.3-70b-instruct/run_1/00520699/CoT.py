from cadquery import cq

# Create a new CadQuery assembly
assembly = cq.Assembly() if hasattr(cq, 'Assembly') else None

if assembly is None:
    print("CadQuery Assembly is not available")
else:
    # Sketch a circle with a diameter of 0.15 units
    circle = cq.Workplane('XY').circle(0.075).extrude(0.0375)

    # Add the circle to the assembly
    assembly.add(circle)

    # Create a long rectangle with dimensions 0.691425 units in length, 0.093715 units in width, and 0.02625 units in height
    rectangle = (
        cq.Workplane('XY')
        .rect(0.691425, 0.093715)
        .extrude(0.02625)
    )

    # Position the rectangle at the top edge of the circle and extend it slightly less than the cylinder
    assembly.add(rectangle.translate((0, 0, 0.0375 - 0.02625 / 2)))

    # Rotate the entire assembly for proper orientation
    result = assembly.rotate((0, 0, 0), (0, 1, 0), 90)

    # Save the output with .val().exportStl("CoT.stl")
    result.val().exportStl("CoT.stl")