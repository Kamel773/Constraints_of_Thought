import cadquery as cq

outer_diameter = 0.503822
outer_radius = outer_diameter / 2
cylinder_height = 0.75
inner_diameter = 0.426316
inner_radius = inner_diameter / 2
hollow_depth = 0.710526
rod_diameter = 0.05921
rod_radius = rod_diameter / 2
rod_length = 0.631579
margin_from_top = 0.049342

# Create the outer cylinder
result = cq.Workplane("XY").circle(outer_radius).extrude(cylinder_height)

# Hollow the cylinder (not all the way through)
result = result.faces("<Z").workplane().circle(inner_radius).extrude(-hollow_depth)

# Position for the rod: margin below the top edge, centered in Y, rod passes through X
rod_center_z = cylinder_height - margin_from_top - (rod_diameter / 2)

rod = (
    cq.Workplane("YZ")
    .center(0, rod_center_z)
    .circle(rod_radius)
    .extrude(rod_length, both=True)
)

result = result.union(rod)

result.val().exportStl("MCTS_with_Const.stl")
