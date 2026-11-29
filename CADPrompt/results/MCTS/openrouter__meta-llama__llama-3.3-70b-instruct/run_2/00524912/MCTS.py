from cadquery import cq

def create_door_hinge():
    # Sketch the larger rectangle in the X-Y plane
    door = cq.Workplane("XY").rect(0.416808, 0.033235).extrude(0.75)

    # Sketch the smaller rectangle in the Y-Z plane
    hinge = (cq.Workplane("YZ")
              .rect(0.065736, 0.211685)  # Note: dimensions are swapped due to YZ plane
              .extrude(0.411987)
              .translate((0, 0.0065309, 0))  # Apply padding
              .rotate((0, 0, 0), (0, 0, 1), 90)  # Rotate 90 degrees around Z-axis
              .translate((0.416808 / 2 - 0.065736 / 2, 0, 0))  # Center at the same point as the larger rectangle
              )

    # Combine the door and hinge
    result = door.union(hinge)

    return result

result = create_door_hinge()
print(result.val().exportStl("MCTS.stl"))