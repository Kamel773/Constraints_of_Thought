from cadquery import cq

def create_rounded_square():
    # Create a new CADQuery workplane
    workplane = cq.Workplane('XY')

    # Draw a square with the specified length and width
    square = workplane.rect(0.74999, 0.73843).extrude(0.11078)

    # Fillet the edges of the square with a radius of 0.038 units
    rounded_square = square.fillet(0.038)

    # Return the rounded square
    return rounded_square

# Create the rounded square and export it to an STL file
result = create_rounded_square().val().exportStl("ToT.stl")