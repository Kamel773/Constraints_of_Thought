from cadquery import cq


def create_3d_object():
    # Create a sketch of a rectangle
    s = cq.Sketch()
    r = s.rect(0.982759, 0.124138)
    # Cut out two small rectangles from the bottom left and bottom right corners
    s = s.faces().rect(0.444828, 0.124138, mode="s")
    s = s.faces().rect(0.444828, 0.124138, mode="s")
    # Extrude the sketch by 0.827586 units
    obj = s.extrude(0.827586)
    # Adjust the final object's position
    obj = obj.translate((0, 0, 0.077586))
    # Center the object with respect to its width
    obj = obj.translate((-(0.982759 / 2), 0, 0))
    return obj


def main():
    obj = create_3d_object()
    # Save the output as an STL file
    obj.val().exportStl("ToT.stl")

if __name__ == "__main__":
    main()