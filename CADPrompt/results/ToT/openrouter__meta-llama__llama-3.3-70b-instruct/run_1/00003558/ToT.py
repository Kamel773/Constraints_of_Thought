from cadquery import cq

def create_rectangular_prism():
    # Create a rectangular prism with the given dimensions
    rectangular_prism = (cq.Workplane("XY")
                       .rect(0.59437, 0.44577)
                       .extrude(0.37148))
    return rectangular_prism

def main():
    # Create the rectangular prism
    result = create_rectangular_prism()
    # Export the result as an STL file
    result.val().exportStl("ToT.stl")

if __name__ == '__main__':
    main()