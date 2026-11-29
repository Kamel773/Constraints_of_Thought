import cadquery as cq

# Define parameters
d_outer = 0.702675  # outer diameter
wall_thickness = 0.049281
width = 0.75

d_inner = d_outer - 2*wall_thickness

# Create the hollow cylinder (pipe)
pipe = (
    cq.Workplane('XY')
    .circle(d_outer/2)
    .circle(d_inner/2)
    .extrude(width)
)

# Create the cutting box to remove a sector
# The box is as tall and deep as the cylinder diameter, and as wide as the cylinder
box_size = d_outer
cut_box = (
    cq.Workplane('XY')
    .box(box_size, box_size, width, centered=(False, True, False))
    .translate((d_outer/2, 0, width/2))
)

# Cut the box from the pipe
done = pipe.cut(cut_box)

done.val().exportStl("CoT.stl")