from cadquery import cq

def create_door_and_hinge():
    # Create the larger rectangle (door)
    door = (cq.Workplane("XY")
              .rect(0.416808, 0.033235)
              .extrude(0.75))

    # Create the smaller rectangle (hinge)
    hinge = (cq.Workplane("YZ")
              .rect(0.211685, 0.065736)
              .extrude(0.411987))

    # Position the hinge centered at the same point as the door but rotated 90 degrees around the Z-axis
    hinge = hinge.rotate((0, 0, 1), (0, 0, 0), 90)

    # Translate the hinge to connect it to the door with a padding of 0.0065309units from the base of the door
    hinge = hinge.translate((0, -0.416808 / 2 + 0.211685 / 2,0.0065309))

    # Combine the door and hinge into a single object
    result = door.union(hinge)

    return result

result = create_door_and_hinge()
result.val().exportStl("CoT_RS.stl")