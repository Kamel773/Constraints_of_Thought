import cadquery as cq

# Define dimensions
length = 0.668421
width = 0.334211
height = 0.668421
circle_dia = 0.2625

# Start a new workplane on the XY plane
result = (
    cq.Workplane("XY")
    # Step 1: Sketch the rectangle
    .rect(length, width)
    .extrude(height)
)

# Step 2: Locate the circle at the top-right corner (X=+length/2, Y=+width/2)
circle_center_x = length / 2
circle_center_y = width / 2

# Step 3: Cut away the circle at the top-right corner
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .moveTo(circle_center_x - length/2, circle_center_y - width/2)  # relative to face center
    .circle(circle_dia / 2)
    .cutBlind(-height)
)

# Export as STL
result.val().exportStl("MCTS.stl")