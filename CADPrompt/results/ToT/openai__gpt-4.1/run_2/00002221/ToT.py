import cadquery as cq

# Dimensions
length = 0.0625  # Long edge
width = 0.75    # Short edge
height = 0.0034 # Thickness

# Create the 'floor' rectangle (lying in XY plane, extruded along Z)
floor = cq.Workplane('XY').rect(length, width).extrude(height)

# Create the 'wall' rectangle (standing up in YZ plane, extruded along X)
# We'll place it so that its bottom long edge touches the top long edge of the floor
wall = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
    .rotate((0,0,0), (1,0,0), 90)  # Rotate so it's vertical
    .translate((0, width/2 + height/2, height/2))  # Move to connect at top edge of the floor
)

# Combine floor and wall
result = floor.union(wall)

# Export as STL
result.val().exportStl('ToT.stl')