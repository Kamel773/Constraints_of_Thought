from cadquery import cq

def create_square():
    # Create a sketch of a square with dimensions 1.5 units by 1.5 units
    s = cq.Workplane("XY").rect(1.5, 1.5)
    # Extrude the sketch to a height of 0.023438 units
    square1 = s.extrude(0.023438)
    
    # Create a sketch of a slightly smaller square, centered at the same position as the original square,
    # with dimensions reduced by a margin of 0.05625 units on each side
    s2 = cq.Workplane("XY").rect(1.5 - 2 * 0.05625, 1.5 - 2 * 0.05625)
    # Extrude the sketch by the same height of 0.023438 units
    square2 = s2.extrude(0.023438)
    
    # Combine the two squares
    result = square1.union(square2)
    
    return result

result = create_square()
result.val().exportStl("ToT.stl")