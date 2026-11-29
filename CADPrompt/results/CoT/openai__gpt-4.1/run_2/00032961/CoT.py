import cadquery as cq

# Parameters
overall_length = 1.49973
width = 0.16071
thickness = 0.05357
hole_diam = 0.080357
radius = width / 2

# Create the main profile: rectangle with semicircular ends
plate = (
    cq.Workplane("XY")
    .rect(overall_length - width, width)
    .extrude(thickness)
    .faces("<Z").workplane().center((overall_length - width) / 2, 0).circle(radius).extrude(thickness)
    .faces("<Z").workplane().center(-(overall_length - width) / 2, 0).circle(radius).extrude(thickness)
)

# Fillet along only the side edges (width edges) with a slightly smaller radius
epsilon = 1e-5  # Small value to avoid full semicircle fillet failure
fillet_radius = radius - epsilon
plate = plate.edges('|Y').fillet(fillet_radius)

# Centers for holes (centered on the semicircular ends)
hole_offset = (overall_length / 2) - (width / 2)
hole_centers = [(-hole_offset, 0), (hole_offset, 0)]

# Cut the holes
plate = plate.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints(hole_centers).hole(hole_diam)

# Export to STL
plate.val().exportStl("CoT.stl")
