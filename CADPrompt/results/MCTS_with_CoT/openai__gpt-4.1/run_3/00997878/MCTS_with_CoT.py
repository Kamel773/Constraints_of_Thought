import cadquery as cq

length = 0.448905
width = 0.75
height = 0.136861

hole_length = 0.328467
hole_width = 0.229927
hole_corner_rad = 0.018
hole_spacing = 0.104015

hole_center_x = (hole_spacing + hole_length) / 2
hole_centers = [hole_center_x, -hole_center_x]

wp = cq.Workplane('XY').rect(length, width).extrude(height)

for x in hole_centers:
    # Create hole 2D profile with filleted corners BEFORE extrude
    hole_profile = (cq.Workplane('XY')
        .center(x, 0)
        .rect(hole_length, hole_width)
        .vertices()
        .fillet(hole_corner_rad))
    # Extrude the profile
    hole_solid = hole_profile.extrude(height + 1e-3)
    # Cut the filleted hole out of the base
    wp = wp.cut(hole_solid)

wp.val().exportStl("MCTS_with_CoT.stl")