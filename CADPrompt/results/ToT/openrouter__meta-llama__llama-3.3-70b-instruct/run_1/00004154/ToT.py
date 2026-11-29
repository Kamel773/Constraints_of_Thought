from cadquery import cq

def create_box():
    # Create a 3D box with the specified dimensions
    box = cq.Workplane("XY").rect(0.70588, 0.40809).extrude(0.22059)
    # Apply a fillet to the vertical edges of the box
    box = box.fillet(0.08)
    # Translate the box so that its base is centered at the origin
    box = box.translate((0, 0, 0.22059 / 2))
    return box

def main():
    box = create_box()
    # Save the box as an STL file
    box.val().exportStl("ToT.stl")

if __name__ == '__main__':
    main()