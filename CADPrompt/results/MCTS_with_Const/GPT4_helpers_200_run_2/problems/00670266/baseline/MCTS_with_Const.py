import cadquery as cq
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
hole_diameter = 0.195965
hole_offset_left = 0.228625
half_length = length / 2
half_width = width / 2
top_left = (-half_length, half_width)
top_right = (half_length, half_width)
def is_top_corner(v):
    pt = (round(v.X, 6), round(v.Y, 6))
    return pt == top_left or pt == top_right
wp = cq.Workplane("XY").rect(length, width)
profile = wp.extrude(height)
profile = profile.edges("|Z and >Y").fillet(fillet_radius)
hole_x = -half_length + hole_offset_left
hole_y = half_width - fillet_radius - hole_diameter / 2 - 1e-4
result = profile.faces(">Z").workplane(centerOption="CenterOfMass").center(hole_x, hole_y).hole(hole_diameter)
result.val().exportStl("MCTS_with_Const.stl")