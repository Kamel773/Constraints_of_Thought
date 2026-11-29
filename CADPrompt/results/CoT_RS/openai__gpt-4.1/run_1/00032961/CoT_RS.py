import cadquery as cq

# Parameters
total_length = 1.49973
rect_width = 0.16071
extrude_height = 0.05357
hole_diameter = 0.080357

# The rectangle length is shortened by rect_width to leave room for semi-circular ends
rect_length = total_length - rect_width
radius = rect_width / 2

# Create the base shape with semi-circular ends
result = (
    cq.Workplane('XY')
    # Draw the center rectangle
    .rect(rect_length, rect_width)
    # Add a semicircle at each end
    .translate((-rect_length/2, 0, 0))
    .circle(radius)
    .translate((rect_length, 0, 0))
    .circle(radius)
    # Sweep along the length to make the two semicircular ends and central rectangle a single profile
    .consolidateWires()
    .extrude(extrude_height)
)

# Positions of the hole centers (at the centers of the semi-circular ends)
hole_offset = (rect_length / 2)
hole_centers = [(-hole_offset, 0), (hole_offset, 0)]

# Cut the holes
for x, y in hole_centers:
    result = (
        result.faces('>Z').workplane(centerOption='CenterOfMass')
        .pushPoints([(x, y)])
        .hole(hole_diameter)
    )

# Export as STL
result.val().exportStl("CoT_RS.stl")
