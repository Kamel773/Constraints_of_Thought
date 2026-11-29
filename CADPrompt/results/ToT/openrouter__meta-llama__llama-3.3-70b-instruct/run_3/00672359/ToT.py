from cadquery import cq

def create_irregular_rhombus():
    # Create a square with each side measuring 0.32592 units
    square = cq.Workplane("XY").rect(0.32592, 0.32592)
    
    # Create a right-angle triangle and attach it to the top of the square
    triangle = (
        cq.Workplane("XY")
        .moveTo(0, 0.32592)
        .lineTo(0.32592, 0.32592)
        .lineTo(0.32592, 0)
        .close()
    )
    
    # Combine the square and triangle
    shape = square.add(triangle)
    
    # Extrude the entire sketch by 0.023387 units to form the 3D object
    irregular_rhombus = shape.extrude(0.023387)
    
    return irregular_rhombus

# Save the output with .val().exportStl("ToT.stl")
result = create_irregular_rhombus()
result.val().exportStl("ToT.stl")