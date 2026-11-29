from cadquery import cq

def create_thermometer():
    # Step 1: Sketch a circle with a diameter of 0.15 units to form the base of the thermometer.
    circle = cq.Workplane('XY').circle(0.15/2).extrude(0.0375)
    
    # Step 3: Create a rectangle with dimensions 0.691425 units in length, 0.093715 units in width, and position it at the top edge of the cylinder, then extrude it to a height of 0.02625 units.
    rectangle = (
        cq.Workplane('XY')
        .rect(0.691425, 0.093715)
        .extrude(0.02625)
        .translate((0, 0, 0.0375 - 0.02625/2))
    )
    
    # Combine the circle and rectangle to form the thermometer assembly
    thermometer = circle.union(rectangle)
    
    # Rotate the assembly for proper orientation
    thermometer = thermometer.rotate((0, 0, 0), (0, 1, 0), 90)
    
    return thermometer

# Create the thermometer and export it to an STL file
result = create_thermometer().val().exportStl("MCTS.stl")