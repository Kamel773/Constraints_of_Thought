from cadquery import cq

def create_square_shaped_object():
    # Create a sketch of a square with dimensions 1.5 units by 1.5 units
    s1 = cq.Sketch()
    s1.rect(1.5, 1.5)
    # Extrude the sketch to a height of 0.023438 units
    r1 = cq.Workplane('XY').add(s1).extrude(0.023438)
    
    # Create a sketch of a slightly smaller square, centered at the same position as the original square,
    # with dimensions reduced by a margin of 0.05625 units on each side
    smaller_size = 1.5 - 2 * 0.05625
    s2 = cq.Sketch()
    s2.rect(smaller_size, smaller_size)
    # Extrude the sketch by the same height of 0.023438 units
    r2 = cq.Workplane('XY').add(s2).extrude(0.023438)
    
    # Combine the two squares to create the final object
    result = r1.union(r2)
    return result

result = create_square_shaped_object()
print(result.val().exportStl("CoT.stl"))