import cadquery as cq

# Parameters
g_outer = 1.5  # outer length/width (square)
padding = 0.17649  # inside padding
height = 0.00265  # extrusion height

g_inner = g_outer - 2 * padding  # inner square side

# Step 1: Create the outer square and extrude
outer_3d = cq.Workplane("XY").rect(g_outer, g_outer).extrude(height)

# Step 2: Cut the inner square hole all the way through
frame_3d = outer_3d.faces('>Z').workplane().rect(g_inner, g_inner).cutThruAll()

# Step 3: Export as STL
frame_3d.val().exportStl("CoT.stl")
