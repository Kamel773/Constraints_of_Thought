from cadquery import cq


def create_corner_brace_plate_connector():
    # Sketch a rectangle with semi-circular ends
    plate = (cq.Workplane("XY")
                .rect(1.49973, 0.16071)
                .fillet(0.080357/2)
                .extrude(0.05357)
              )
    # Create two holes near the center of the semi-circular ends
    hole1 = (cq.Workplane("XY")
               .circle(0.0401785).extrude(0.05357)
               .translate((0.374865, 0))
              )
    hole2 = (cq.Workplane("XY")
               .circle(0.0401785).extrude(0.05357)
               .translate((1.12486, 0))
              )
    # Subtract the holes from the plate
    connector = plate.cut(hole1).cut(hole2)
    return connector

# Create and export the corner brace plate connector
connector = create_corner_brace_plate_connector()
print(connector.val().exportStl("ToT.stl"))