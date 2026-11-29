import cadquery as cq

# Parameters
outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness

# Create hollow cylinder (pipe)
pipe = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(width)
)

# Box dimensions: height and depth = outer_diameter, width = width
box_size = outer_diameter
box = (
    cq.Workplane("XY")
    .box(box_size, box_size, width, centered=(True, True, False))
    .translate((box_size / 2, 0, 0))
)

# Cut the box from the pipe to create the open sector
result = pipe.cut(box)

# Ensure the outer diameter remains correct by checking the bounding box (optional)
# Export the final solid
result.val().exportStl("MCTS_with_Const.stl")
