from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.448905 units and a width of 0.75 units
result = cq.Workplane("XY").rect(0.448905, 0.75)

# Step 2: Create two symmetrical rectangular holes within the rectangle
hole_length = 0.328467
hole_width = 0.229927
hole_spacing = 0.104015
hole_radius = 0.01  # radius for rounded corners
result = result.extrude(0.136861).faces("<Z").workplane().moveTo(-0.2244525, hole_spacing/2 + hole_width/2).rect(hole_length, hole_width).cutThruAll().faces("<Z").workplane().moveTo(-0.2244525, -(hole_spacing/2 + hole_width/2)).rect(hole_length, hole_width).cutThruAll()

# Step 3: Fillet the edges
result = result.edges().fillet(hole_radius)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")