import cadquery as cq

# Dimensions
length = 1.5
width = 0.52105
height = 0.15789
semi_diameter = 1.701232

# Step 1: Create the rectangular prism
result = cq.Workplane('XY').box(length, width, height)

# Step 2: Create the semi-circular sketch on the center of one long face (side face along X axis)
# The face is offset from the center by width/2 along Y; we select the (-Y) face
# The semi-circle will be centered at the midpoint of the long face
semi_center_x = 0
semi_center_y = -width/2
semi_center_z = 0

# Move to the (-Y) face and sketch the semi-circle
semi_sketch = (
    cq.Workplane('XY')
    .workplane(offset=semi_center_y)
    .center(0, 0)
    .moveTo(-semi_diameter/2, 0)
    .threePointArc((0, semi_diameter/2), (semi_diameter/2, 0))
    .lineTo(semi_diameter/2, -height)
    .lineTo(-semi_diameter/2, -height)
    .close()
)

# Step 3: Cut the extruded semi-circular section through the prism
# Extrude through the prism's height (height + some margin)
cut = semi_sketch.extrude(height*2)
result = result.cut(cut)

result.val().exportStl("MCTS_with_CoT.stl")