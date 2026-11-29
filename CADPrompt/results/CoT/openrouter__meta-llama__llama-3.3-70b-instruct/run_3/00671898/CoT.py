from cadquery import cq

def create_mountain_profile():
    # Define the points for the profile
    p1 = (0, 0)
    p2 = (0.226, 0.102138)
    p3 = (0.337, 0.059507)
    p4 = (0.337 + 0.0125, 0.135891)
    p5 = (0.676776 -0.0125,0.05773)
    p6 = (0.676776, 0.089704)
    p7 = (0.676776, 0)
    p8 = (0, 0)

    # Create the profile using CadQuery
    profile = (cq.Workplane('XY')
                .polyline([p1, p2, p3, p4, p5, p6, p7, p8])
                .close()
                .extrude(0.75)
                .translate((-.349931, 0, 0)))

    return profile

result = create_mountain_profile()
result.val().exportStl("CoT.stl")