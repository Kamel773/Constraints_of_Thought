import cadquery as cq
length = 1.5
width = 1.02857
height = 0.17143
hole_dia = 0.095635
inset_x = 0.263507
inset_y = 0.219429
# Create the base box
base = cq.Workplane('XY').box(length, width, height)
# Calculate Z coordinate for holes: top face is at +height/2
z_top = height / 2
# Calculate hole centers, all on top face (Z = +height/2)
hole_centers = [
    (-length/2 + inset_x, -width/2 + inset_y),
    (length/2 - inset_x, -width/2 + inset_y),
    (-length/2 + inset_x, width/2 - inset_y),
    (length/2 - inset_x, width/2 - inset_y)
]
# Drill holes from the top face, fully through
result = base.faces('>Z').workplane(centerOption='ProjectedOrigin').pushPoints(hole_centers).hole(hole_dia)
result.val().exportStl("MCTS_with_Const.stl")
