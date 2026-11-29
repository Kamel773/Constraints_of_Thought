import cadquery as cq

# Step 1: Create the base rectangle and extrude
length = 0.345         # Given length
width = 0.0024         # Given width
thickness = 0.002      # Marginal extrusion (use a small value, e.g., 0.002 units)
base = cq.Workplane('XY').rect(length, width).extrude(thickness)

# Step 2: Add the small rod at one corner, pointing upwards
rod_width = 0.00375
rod_length = 0.0075    # The 'depth' along the X axis
rod_height = 0.75      # The height (extrude upwards)

# The rod should be at one corner (let's choose the lower left corner of the base rectangle)
# The base is on XY, extruded along Z (thickness). The rod rises from the top surface of the base.
# Place the rod so its X and Y edges are flush with the base corner
rod_x = -length/2 + rod_length/2  # Center of rod along X, at the left edge
rod_y = -width/2 + rod_width/2    # Center of rod along Y, at the bottom edge
rod_z = thickness                 # On top of the base

rod = (cq.Workplane('XY')
         .transformed(offset=(rod_x, rod_y, rod_z))
         .rect(rod_length, rod_width)
         .extrude(rod_height))

# Combine base and rod
result = base.union(rod)

# Export
result.val().exportStl("CoT_RS.stl")