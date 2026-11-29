import cadquery as cq

# Parameters
outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness
radius = outer_diameter / 2

# 1. Create a new model and make the hollow cylinder
pipe = (
    cq.Workplane('XY')
    .circle(radius)
    .circle(inner_diameter/2)
    .extrude(width)
)

# 2. Prepare the box to cut out a sector
# The box dimensions: height and depth equal to outer diameter, width is the same as the pipe
box_size = outer_diameter
box = (
    cq.Workplane('XY')
    .box(box_size, box_size, width, centered=(False, True, False))
    .translate((radius, 0, width/2))
)

# 3. Subtract the box from the hollow cylinder to remove a sector
result = pipe.cut(box)

# 4. Export the result as STL
result.val().exportStl("MCTS_with_Const.stl")