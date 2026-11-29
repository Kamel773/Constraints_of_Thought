import cadquery as cq

length = 1.10769
width = 0.474725
height = 0.18989
cylinder_diameter = length / 2
cylinder_height = width
connector_diameter = cylinder_diameter
connector_height = cylinder_height / 2
inner_cylinder_diameter = 0.194358
inner_box_size = inner_cylinder_diameter

# Create the base box
base = cq.Workplane('XY').rect(length, width).extrude(height)

# Create the cylinder
cylinder = (
    cq.Workplane('XY')
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
    .translate((length / 2 - cylinder_diameter / 2,0, height))
)

# Create the connector box
connector = (
    cq.Workplane('XY')
    .circle(connector_diameter / 2)
    .extrude(connector_height)
    .translate(
        (
            length /2 - connector_diameter / 2,
            0,
            height + cylinder_height - connector_height / 2,
        )
    )
)

# Create the inner cylinder
inner_cylinder = (
    cq.Workplane('XY')
    .circle(inner_cylinder_diameter / 2)
    .extrude(cylinder_height + connector_height + height)
    .translate((length / 2 - inner_cylinder_diameter / 2, 0, 0))
)

# Create the inner box
inner_box = (
    cq.Workplane('XY')
    .rect(inner_box_size, inner_box_size)
    .extrude(cylinder_height + connector_height + height)
    .translate(
        (
            length / 2 - inner_box_size / 2,
            0,
            0,
        )
    )
)

# Create the arm
arm_points = [(0, 0.316484), (-0.056, 0.483119), (length /2, 0.613244), (length / 2, 0.434708)]
arm = (
    cq.Workplane('XY')
    .polyline(arm_points)
    .extrude(width)
    .translate((0, -width / 2, height + cylinder_height + connector_height / 2))
)

# Assemble the part
part = (
    base
    .union(cylinder)
    .union(connector)
    .union(arm)
    .cut(inner_cylinder)
    .cut(inner_box)
)

# Save the part to an STL file
part.val().exportStl('CoT_RS.stl')