import cadquery as cq

# Parameters
d_outer = 0.702675  # Outer diameter
wall_thickness = 0.049281
width = 0.75

d_inner = d_outer - 2 * wall_thickness
radius_outer = d_outer / 2
radius_inner = d_inner / 2

# 1. Sketch two concentric circles on the base plane
def make_hollow_cylinder():
    return (
        cq.Workplane("XY")
        .circle(radius_outer)
        .circle(radius_inner)
        .extrude(width)
    )

hollow_cylinder = make_hollow_cylinder()

# 2. Create the cutting box
# The box has height and depth = d_outer, and width = cylinder width
box_height = d_outer
box_depth = d_outer
box_width = width

# Position the box so that it removes a sector from the side
# Let's put the box so that one face is tangent to the center of the cylinder, i.e., the box protrudes into the cylinder, removing a segment
# We'll position the box so that its X face is at X=0 (cylinder center), and extends in +X direction
box_center_x = box_depth/2  # since box runs from X=0 to X=+d_outer
box_center_y = 0
box_center_z = box_width/2

cut_box = (
    cq.Workplane("XY")
    .box(box_depth, box_height, box_width)
    .translate((box_center_x, box_center_y, box_center_z))
)

# 3. Cut the box from the hollow cylinder
pipe_with_cut = hollow_cylinder.cut(cut_box)

# Export as STL
pipe_with_cut.val().exportStl("MCTS.stl")