import cadquery as cq

length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08

# Create the box centered at the base (z=0), i.e., bottom face at z=0
def box_centered_at_base(length, width, height):
    # By default, CQ centers boxes at the origin; shift up by height/2
    return cq.Workplane("XY").box(length, width, height).translate((0, 0, height/2))

box = box_centered_at_base(length, width, height)
# Select all vertical edges (parallel to Z) and fillet them
result = box.edges("|Z").fillet(fillet_radius)

result.val().exportStl("MCTS_with_Const.stl")
