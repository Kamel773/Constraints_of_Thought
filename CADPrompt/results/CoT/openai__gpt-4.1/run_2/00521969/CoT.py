import cadquery as cq

# Parameters
data = {
    'length': 0.74999,
    'width': 0.73843,
    'height': 0.11078,
    'corner_radius': 0.038
}

# Step 1: Create a 2D rectangle, extrude it to get a solid
result = (
    cq.Workplane('XY')
    .rect(data['length'], data['width'])
    .extrude(data['height'])
)

# Step 2: Fillet all appropriate edges (including vertical ones)
result = result.edges().fillet(data['corner_radius'])

# Step 3: Export as STL
result.val().exportStl("CoT.stl")
