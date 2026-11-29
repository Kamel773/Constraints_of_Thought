import cadquery as cq

# Dimensions
length = 0.0625  # long edge
width = 0.75    # short edge
height = 0.0034 # extrusion height

# Create the first rectangle (floor)
floor = (cq.Workplane('XY')
         .rect(length, width)
         .extrude(height))

# Create the second rectangle (wall), perpendicular to the first
# We'll align its long edge with the long edge of the floor at y = width/2
# It will be upright along the YZ plane, so we start on YZ and extrude along X
wall = (cq.Workplane('YZ')
        .rect(length, width)
        .extrude(height)
        # Move so that its bottom edge aligns with the edge of the floor
        .translate((length/2, width/2, height)))
        
# Combine the two solids
result = floor.union(wall)

# Export to STL
result.val().exportStl("CoT.stl")