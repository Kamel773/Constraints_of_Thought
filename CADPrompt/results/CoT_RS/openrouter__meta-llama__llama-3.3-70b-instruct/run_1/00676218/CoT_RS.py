from cadquery import cq


def create_3d_object():
    # Create a sketch of a square with dimensions 1.5 units by 1.5 units
    s1 = cq.Sketch()
    s1_rect = s1.rect(1.5, 1.5)
    # Extrude the sketch to a height of 0.023438 units
    r1= s1_rect.extrude(0.023438).val()
    
    # Create a sketch of a slightly smaller square, centered at the same position as the original square,
    # with dimensions reduced by a margin of 0.05625 units on each side
    s2 = cq.Sketch()
    s2_rect = s2.rect(1.5 - 2 * 0.05625, 1.5 - 2 *0.05625)
    # Extrude the sketch by the same height of 0.023438 units
    r2= s2_rect.extrude(0.023438).val()
    
    # Combine the two extruded shapes to create the final object
    result = r1.union(r2)
    return result


def main():
    result = create_3d_object()
    result.exportStl("CoT_RS.stl")

if __name__ == "__main__":
    main()