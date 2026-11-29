import cadquery as cq

# Step 1: Create a cylinder with height 0.6 units and diameter 1.5 units
height = 0.6
diameter = 1.5
radius = diameter / 2
cyl = cq.Workplane("XY").circle(radius).extrude(height)

# Step 2: Shell the top face inward by 0.075 units
# The top face is the face with normal in +Z
shelled = cyl.faces("+Z").shell(-0.075)

# Step 3: Translate so that the base is centered at the origin (bottom face at z=0)
# By default, cylinder base is at z=0; no translation needed unless the origin is elsewhere
# But to be explicit, move so that base is at z=0 (if not already)
shelled_translated = shelled.translate((0, 0, 0))

# Export to STL
shelled_translated.val().exportStl("MCTS.stl")