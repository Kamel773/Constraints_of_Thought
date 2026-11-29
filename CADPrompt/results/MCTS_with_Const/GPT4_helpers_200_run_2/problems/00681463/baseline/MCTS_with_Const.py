import cadquery as cq
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855
wp = cq.Workplane('XY')
box = wp.box(length, width, height)
# Only fillet if the fillet radius is less than half the minimum box dimension
min_dim = min(length, width, height) / 2.0
if fillet_radius < min_dim:
    # Select the four vertical edges along the X axis (long edges at top and bottom)
    edges = box.edges("|X and (>Z or <Z)")
    result = edges.fillet(fillet_radius)
else:
    result = box
result.val().exportStl("MCTS_with_Const.stl")