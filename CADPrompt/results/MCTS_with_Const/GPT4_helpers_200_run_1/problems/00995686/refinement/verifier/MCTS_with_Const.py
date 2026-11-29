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

# Create the cutting box
# Box dimensions: length (X, along circumference) = outer_diameter, width (Y, vertical) = outer_diameter, height (Z, extrusion) = width
# Centered at origin in XY, then shifted so it removes a sector from the side
box = (
    cq.Workplane("XY")
    .box(outer_diameter, outer_diameter, width, centered=(True, True, False))
    .translate((outer_diameter / 2, 0, 0))
)

# Cut the box from the pipe to create the open sector
result = pipe.cut(box)

# Export the final solid
result.val().exportStl("MCTS_with_Const.stl")
