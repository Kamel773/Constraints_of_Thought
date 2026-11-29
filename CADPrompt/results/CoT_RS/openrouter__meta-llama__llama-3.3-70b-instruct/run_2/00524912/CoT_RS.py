from cadquery import cq

def create_door_and_hinge():
    # Create the larger rectangle (door)
    door = (cq.Workplane("XY")
               .rect(0.416808, 0.033235)
               .extrude(0.75))

    # Create the smaller rectangle (hinge)
    hinge = (cq.Workplane("YZ")
               .rect(0.211685, 0.065736)
               .extrude(0.411987)
               .rotate((0, 0, 1), (0, 0, 0), 90)
               .translate((0.416808 / 2 -0.211685/ 2, -0.033235/ 2 + 0.065736/ 2 - 0.0065309, 0)))

    # Combine the door and hinge
    result = door.union(hinge)
    return result

result = create_door_and_hinge()
print(result.val().exportStl("CoT_RS.stl"))