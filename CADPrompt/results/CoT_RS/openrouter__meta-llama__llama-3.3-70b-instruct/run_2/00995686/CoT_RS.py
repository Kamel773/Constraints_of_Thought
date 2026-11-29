from cadquery import cq


def create_open_pipe():
    # Create a hollow cylinder
    outer_diameter = 0.702675
    wall_thickness = 0.049281
    width = 0.75
    inner_diameter = outer_diameter - 2 * wall_thickness
    cylinder = (cq.Workplane("XY")
                 .circle(outer_diameter / 2)
                 .extrude(width)
                 .faces("<Z")
                 .circle(inner_diameter / 2)
                 .extrude(width))
    # Cut out a sector of the hollow cylinder
    box_width = width
    box_height = outer_diameter
    box_depth = outer_diameter
    box = (cq.Workplane("XY")
           .rect(box_width, box_depth)
           .extrude(box_height))
    open_pipe = cylinder.cut(box)
    return open_pipe

result = create_open_pipe()
result.val().exportStl("CoT_RS.stl")