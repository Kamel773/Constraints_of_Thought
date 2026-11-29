import cadquery as cq

# Dimensions
base_length = 0.3        # bottom base of trapezium
top_length = 0.225      # top base of trapezium
height = 0.1875         # vertical height between bases
extrude_length = 0.75   # prism length (along Z)

# The trapezium will be centered at the origin on the XY plane
# We'll define the bottom base at y = -height/2, and the top base at y = +height/2

# Calculate corner points (clockwise, starting from bottom-left)
bl = (-base_length/2, -height/2)
br = ( base_length/2, -height/2)
tr = ( top_length/2,  height/2)
tl = (-top_length/2,  height/2)

profile = cq.Workplane("XY").polyline([bl, br, tr, tl, bl]).close()

# Extrude the trapezium sketch to form the prism
prism = profile.extrude(extrude_length)

# Export as STL
prism.val().exportStl("MCTS.stl")