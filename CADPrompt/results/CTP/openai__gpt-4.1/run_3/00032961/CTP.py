import cadquery as cq

# Plate parameters
plate_length = 1.49973
plate_width = 0.16071
plate_thickness = 0.05357
hole_diameter = 0.080357

# Create the base rectangle and two semicircular ends as wires, then make a face and extrude
base = (
    cq.Workplane('XY')
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)
# Add left semicircle
left_cylinder = (
    cq.Workplane('XY')
    .center(-plate_length/2, 0)
    .circle(plate_width/2)
    .extrude(plate_thickness)
)
# Add right semicircle
right_cylinder = (
    cq.Workplane('XY')
    .center(plate_length/2, 0)
    .circle(plate_width/2)
    .extrude(plate_thickness)
)
# Combine all solids
result = base.union(left_cylinder).union(right_cylinder)

# Add holes
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .pushPoints([(plate_length/2, 0), (-plate_length/2, 0)])
    .hole(hole_diameter)
)

# Export the result
result.val().exportStl('CTP.stl')