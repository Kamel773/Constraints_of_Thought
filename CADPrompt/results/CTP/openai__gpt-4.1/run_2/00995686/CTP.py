import cadquery as cq

outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness
box_size = outer_diameter

# Create the hollow cylinder
hollow_cylinder = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .extrude(width)
    .cut(
        cq.Workplane('XY').circle(inner_diameter / 2).extrude(width)
    )
)

# Cutting box (removed invalid 'center' argument)
cutting_box = (
    cq.Workplane('XY')
    .box(box_size, width, box_size)
    .translate((0, 0, 0))
)

# Cut the box from the hollow cylinder
result = hollow_cylinder.cut(cutting_box)

# Export the result to STL
result.val().exportStl('CTP.stl')