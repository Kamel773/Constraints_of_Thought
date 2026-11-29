from cadquery import cq

def create_thermometer():
    # Create a small cylinder
    cylinder = (cq.Workplane("XY")
                 .circle(0.15 / 2)
                 .extrude(0.0375))

    # Create a long rectangle
    rectangle = (cq.Workplane("XY")
                 .rect(0.691425, 0.093715)
                 .extrude(0.02625))

    # Position the rectangle at the top edge of the circle
    assembly = (cylinder
                .union(rectangle.translate((0, 0, 0.0375 -0.02625))))

    # Rotate the entire assembly for proper orientation
    thermometer = assembly.rotate((0, 0, 0), (0, 1, 0), 90)

    return thermometer

# Create and export the thermometer
thermometer = create_thermometer()
result = thermometer.val().exportStl("CoT.stl")