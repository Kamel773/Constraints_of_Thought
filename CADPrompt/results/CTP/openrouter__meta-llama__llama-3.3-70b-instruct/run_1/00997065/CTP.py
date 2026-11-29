import cadquery as cq


def create_ctp():
    # Create the base rectangle
    result = cq.Workplane('XY').rect(1.1056, 1.22951).extrude(0.122951)
    # Fillet the edges of the base rectangle
    result = result.fillet(0.1)
    # Create the first workplane offset from the base rectangle
    workplane1 = result.workplane(offset=0.368852/2)
    # Create a rectangle on the first workplane
    rect1 = workplane1.rect(1.76342, 0.368852).extrude(0.122951)
    # Create the second workplane offset from the base rectangle
    workplane2 = result.workplane(offset=-0.368852/2)
    # Create a rectangle on the second workplane
    rect2 = workplane2.rect(1.76342, 0.368852).extrude(0.122951)
    # Combine the base rectangle, the first rectangle, and the second rectangle
    result = result.union(rect1).union(rect2)
    return result


def main():
    result = create_ctp()
    # Export the result as an STL file
    result.val().exportStl('CTP.stl')

if __name__ == '__main__':
    main()